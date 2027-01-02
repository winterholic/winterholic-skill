import hashlib
import os
import signal
import socket
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def burn(bad, total, target):
    if not 0 <= bad <= total or not 0 < target < 1:
        raise ValueError('invalid SLI')
    return None if total == 0 else bad / total / (1-target)


def recv_exact(sock, size):
    data = bytearray()
    while len(data) < size:
        part = sock.recv(size-len(data))
        if not part:
            raise EOFError('incomplete frame')
        data.extend(part)
    return bytes(data)


class Contracts(unittest.TestCase):
    def test_graceful_signal(self):
        code = "import signal,sys; signal.signal(signal.SIGTERM, lambda *_: sys.exit(0)); print('ready',flush=True); signal.pause()"
        with subprocess.Popen([sys.executable, '-u', '-c', code], stdout=subprocess.PIPE, text=True) as proc:
            try:
                self.assertEqual(proc.stdout.readline().strip(), 'ready')
                proc.send_signal(signal.SIGTERM)
                self.assertEqual(proc.wait(timeout=3), 0)
            finally:
                if proc.poll() is None:
                    proc.kill()
                    proc.wait()

    def test_unlinked_open_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'log'
            path.write_bytes(b'payload')
            with path.open('rb') as handle:
                path.unlink()
                self.assertFalse(path.exists())
                self.assertEqual(os.fstat(handle.fileno()).st_nlink, 0)
                self.assertEqual(handle.read(), b'payload')

    def test_artifact_digest_and_activation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old, candidate, active = (root/name for name in ('old','candidate','active'))
            old.write_bytes(b'v1'); candidate.write_bytes(b'v2'); active.write_bytes(old.read_bytes())
            expected = digest(candidate)
            candidate.write_bytes(b'bad')
            self.assertNotEqual(digest(candidate), expected)
            self.assertEqual(active.read_bytes(), b'v1')
            candidate.write_bytes(b'v2')
            self.assertEqual(digest(candidate), expected)
            os.replace(candidate, active)
            self.assertEqual(active.read_bytes(), b'v2')
            os.replace(old, active)
            self.assertEqual(active.read_bytes(), b'v1')

    def test_database_restore_and_business_invariant(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = sqlite3.connect(root/'live.db'); dst = sqlite3.connect(root/'backup.db')
            try:
                src.execute('CREATE TABLE orders(id INTEGER PRIMARY KEY, amount INTEGER NOT NULL CHECK(amount>0))')
                src.execute('INSERT INTO orders VALUES(1,50)'); src.commit()
                src.backup(dst)
                src.execute('INSERT INTO orders VALUES(2,75)'); src.commit()
            finally:
                src.close(); dst.close()
            restored = sqlite3.connect(root/'backup.db')
            try:
                self.assertEqual(restored.execute('PRAGMA integrity_check').fetchone(), ('ok',))
                self.assertEqual(restored.execute('SELECT count(*),sum(amount) FROM orders').fetchone(), (1,50))
            finally:
                restored.close()

    def test_partial_frame_and_eof(self):
        a,b = socket.socketpair()
        with a,b:
            a.settimeout(2)
            b.sendall(b'abc'); b.shutdown(socket.SHUT_WR)
            self.assertEqual(recv_exact(a,2), b'ab')
            with self.assertRaises(EOFError):
                recv_exact(a,2)

    def test_burn_and_missing(self):
        self.assertAlmostEqual(burn(50,10000,0.999),5)
        self.assertIsNone(burn(0,0,0.999))
        self.assertEqual(burn(0,100,0.999),0)

    def test_dst_overlap_and_missing_slot(self):
        zone = ZoneInfo('America/New_York')
        first = datetime(2026,11,1,1,30,tzinfo=zone,fold=0)
        second = first.replace(fold=1)
        self.assertEqual((second.astimezone(timezone.utc)-first.astimezone(timezone.utc)).total_seconds(),3600)
        missing = datetime(2026,3,8,2,30,tzinfo=zone)
        roundtrip = missing.astimezone(timezone.utc).astimezone(zone)
        self.assertNotEqual(missing.replace(tzinfo=None),roundtrip.replace(tzinfo=None))

    def test_nginx_proxy_uri_contract(self):
        import http.server
        import shutil
        import threading
        import urllib.request
        import time
        nginx = shutil.which('nginx')
        if not nginx:
            self.skipTest('nginx unavailable')
        class Echo(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                data = self.path.encode()
                self.send_response(200); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
            def log_message(self,*args):
                pass
        with tempfile.TemporaryDirectory() as tmp, http.server.ThreadingHTTPServer(('127.0.0.1',0),Echo) as upstream:
            thread = threading.Thread(target=upstream.serve_forever,daemon=True); thread.start()
            try:
                with socket.socket() as sock:
                    sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
                u=upstream.server_port
                config=Path(tmp)/'nginx.conf'
                config.write_text(f'pid {tmp}/nginx.pid; error_log {tmp}/error.log; events {{}} http {{ access_log off; client_body_temp_path {tmp}/body; proxy_temp_path {tmp}/proxy; server {{ listen 127.0.0.1:{port}; location /keep/ {{ proxy_pass http://127.0.0.1:{u}; }} location /strip/ {{ proxy_pass http://127.0.0.1:{u}/; }} }} }}')
                cmd=[nginx,'-p',tmp+'/', '-c',str(config)]
                subprocess.run(cmd+['-t'],check=True,capture_output=True)
                with subprocess.Popen(cmd+['-g','daemon off;'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE) as proc:
                    try:
                        base=f'http://127.0.0.1:{port}'
                        for _ in range(50):
                            try:
                                with urllib.request.urlopen(base+'/keep/x?q=1',timeout=1) as resp:
                                    self.assertEqual(resp.read(),b'/keep/x?q=1')
                                break
                            except OSError:
                                if proc.poll() is not None: raise
                                time.sleep(.03)
                        else:
                            self.fail('nginx did not become ready')
                        with urllib.request.urlopen(base+'/strip/x?q=1',timeout=2) as resp:
                            self.assertEqual(resp.read(),b'/x?q=1')
                    finally:
                        if proc.poll() is None:
                            proc.send_signal(signal.SIGQUIT)
                            try: proc.wait(timeout=3)
                            except subprocess.TimeoutExpired: proc.kill(); proc.wait()
            finally:
                upstream.shutdown(); thread.join(timeout=3)


if __name__ == '__main__':
    unittest.main()
