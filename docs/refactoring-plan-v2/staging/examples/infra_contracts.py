"""Local-only operations contracts. No external hosts or production changes."""
import hashlib
import http.client
import json
import shutil
import socket
import subprocess
import tempfile
import threading
import time
from fractions import Fraction
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

results = []
def check(name, actual, expected, scope='model'):
    assert actual == expected, (name, actual, expected)
    results.append(dict(name=name, actual=actual, expected=expected, scope=scope, status='PASS'))

# Immutable bytes, not actual OCI image identity.
a, b = b'build-a', b'build-b'
check('mutable_label_different_content', hashlib.sha256(a).digest() != hashlib.sha256(b).digest(), True)
# Request-based SLO; absent observations are not success.
def burn(bad, total, allowed):
    return Fraction(bad, total) / allowed if total else None
check('burn_rate', str(burn(10, 1000, Fraction(1, 1000))), '10')
check('no_traffic_unknown', burn(0, 0, Fraction(1, 1000)), None)
check('fast_budget_spend_fraction', str(Fraction(144, 10) / (30 * 24)), '1/50')
# Closed loop model: 10 clients, no think time, duration 10s.
check('closed_fast_completions', 10 * (10 // 1), 100)
check('closed_slow_completions', 10 * (10 // 2), 50)
check('open_scheduled_arrivals_unchanged', 10 * 10, 100)
# Guest capacity arithmetic is not physical memory pressure telemetry.
check('guest_capacity_overcommit', sum([12, 12, 8]) > 28, True)
# Code rollback compatibility is a declared contract, not a DB migration test.
check('old_reader_incompatible', {'id', 'old_value'} <= {'id', 'new_value'}, False)

class Handler(BaseHTTPRequestHandler):
    ready = False
    def do_GET(self):
        status = 503 if self.path == '/ready' and not self.ready else 200
        body = self.path.encode()
        self.send_response(status)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *args):
        pass

def get(port, path):
    c = http.client.HTTPConnection('127.0.0.1', port, timeout=2)
    try:
        c.request('GET', path)
        r = c.getresponse()
        return [r.status, r.read().decode()]
    finally:
        c.close()

server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
try:
    upstream = server.server_port
    check('live_not_ready', get(upstream, '/live')[0], 200, 'local HTTP')
    check('readiness_failure', get(upstream, '/ready')[0], 503, 'local HTTP')
    Handler.ready = True
    check('readiness_recovery', get(upstream, '/ready')[0], 200, 'local HTTP')
    nginx = shutil.which('nginx')
    if nginx:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            with socket.socket() as s:
                s.bind(('127.0.0.1', 0))
                port = s.getsockname()[1]
            conf = p / 'nginx.conf'
            conf.write_text(f'''pid {p}/nginx.pid;
error_log {p}/error.log;
events {{ worker_connections 32; }}
http {{ access_log off;
client_body_temp_path {p}/body;
proxy_temp_path {p}/proxy;
fastcgi_temp_path {p}/fastcgi;
uwsgi_temp_path {p}/uwsgi;
scgi_temp_path {p}/scgi;
server {{ listen 127.0.0.1:{port};
location /api/ {{ proxy_pass http://127.0.0.1:{upstream}/; }}
}} }}
''')
            cmd = [nginx, '-p', str(p), '-c', str(conf)]
            run = subprocess.run(cmd + ['-t'], capture_output=True, text=True)
            check('nginx_config_syntax', run.returncode, 0, 'actual nginx')
            proc = subprocess.Popen(cmd + ['-g', 'daemon off;'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try:
                for _ in range(100):
                    try:
                        response = get(port, '/api/ready')
                        break
                    except OSError:
                        if proc.poll() is not None:
                            raise RuntimeError('nginx exited')
                        time.sleep(0.02)
                else:
                    raise RuntimeError('nginx startup timed out')
                check('nginx_upstream_uri', response, [200, '/ready'], 'actual nginx')
                Handler.ready = False
                check('nginx_upstream_status', get(port, '/api/ready'), [503, '/ready'], 'actual nginx')
            finally:
                proc.terminate()
                proc.wait(timeout=5)
    else:
        results.append(dict(name='nginx', status='NOT_RUN', scope='binary missing'))
finally:
    server.shutdown()
    server.server_close()
    thread.join(timeout=2)
print(json.dumps(results, indent=2))
