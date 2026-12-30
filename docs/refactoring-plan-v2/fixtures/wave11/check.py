import datetime as dt
import hashlib
import os
from pathlib import Path
import signal
import socket
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from zoneinfo import ZoneInfo


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class OpsContracts(unittest.TestCase):
    def test_restore_and_integrity(self):
        with tempfile.TemporaryDirectory() as root:
            p = Path(root)
            with sqlite3.connect(p / 'source.db') as source:
                source.executescript('CREATE TABLE records(id INTEGER PRIMARY KEY, value TEXT); INSERT INTO records VALUES(1,"original"),(2,"saved");')
                with sqlite3.connect(p / 'backup.db') as backup:
                    source.backup(backup)
                source.execute('DELETE FROM records WHERE id=2')
            original_hash = digest(p / 'backup.db')
            (p / 'restore.db').write_bytes((p / 'backup.db').read_bytes())
            self.assertEqual(digest(p / 'restore.db'), original_hash)
            with sqlite3.connect(p / 'restore.db') as restored:
                self.assertEqual(restored.execute('PRAGMA integrity_check').fetchone(), ('ok',))
                self.assertEqual(restored.execute('SELECT * FROM records ORDER BY id').fetchall(), [(1, 'original'), (2, 'saved')])
            (p / 'damaged.db').write_bytes(b'not a backup')
            self.assertNotEqual(digest(p / 'damaged.db'), original_hash)

    @unittest.skipUnless(os.name == 'posix', 'POSIX signal fixture')
    def test_graceful_termination(self):
        with tempfile.TemporaryDirectory() as root:
            marker = Path(root) / 'cleaned'
            program = ('import pathlib,signal,sys\n'
                       'def stop(*args):\n'
                       '    pathlib.Path(sys.argv[1]).write_text("closed")\n'
                       '    sys.exit(0)\n'
                       'signal.signal(signal.SIGTERM, stop)\n'
                       'print("READY",flush=True)\n'
                       'while True: signal.pause()\n')
            child = subprocess.Popen([sys.executable, '-u', '-c', program, str(marker)], stdout=subprocess.PIPE, text=True)
            try:
                import select
                self.assertTrue(select.select([child.stdout], [], [], 3)[0])
                self.assertEqual(child.stdout.readline().strip(), 'READY')
                child.terminate()
                self.assertEqual(child.wait(timeout=3), 0)
                self.assertEqual(marker.read_text(), 'closed')
            finally:
                if child.poll() is None:
                    child.kill()
                    child.wait(timeout=3)
                child.stdout.close()

    def test_stream_partial_read(self):
        sender, receiver = socket.socketpair()
        with sender, receiver:
            receiver.settimeout(1)
            sender.sendall(b'abc')
            sender.sendall(b'def')
            sender.shutdown(socket.SHUT_WR)
            chunks = []
            while True:
                part = receiver.recv(2)
                if not part:
                    break
                chunks.append(part)
            self.assertEqual(b''.join(chunks), b'abcdef')
            self.assertTrue(all(len(chunk) <= 2 for chunk in chunks))

    def test_artifact_activation_and_rollback(self):
        with tempfile.TemporaryDirectory() as root:
            p = Path(root)
            old, new = p / 'old', p / 'new'
            old.write_bytes(b'version1')
            new.write_bytes(b'version2')
            manifest = {'old': digest(old), 'new': digest(new)}
            pointer = p / 'active'
            pointer.write_text('old')
            def activate(name, expected):
                if digest(p / name) != expected:
                    return False
                pending = p / 'pending'
                pending.write_text(name)
                os.replace(pending, pointer)
                return True
            self.assertFalse(activate('new', manifest['old']))
            self.assertEqual(pointer.read_text(), 'old')
            self.assertTrue(activate('new', manifest['new']))
            self.assertEqual(pointer.read_text(), 'new')
            self.assertTrue(activate('old', manifest['old']))
            self.assertEqual(pointer.read_text(), 'old')

    def test_dst_gap_and_overlap(self):
        zone = ZoneInfo('America/New_York')
        def instants(local):
            result = set()
            for fold in (0, 1):
                aware = local.replace(tzinfo=zone, fold=fold)
                utc = aware.astimezone(dt.timezone.utc)
                if utc.astimezone(zone).replace(tzinfo=None) == local:
                    result.add(utc)
            return result
        self.assertEqual(len(instants(dt.datetime(2026, 3, 8, 2, 30))), 0)
        self.assertEqual(len(instants(dt.datetime(2026, 11, 1, 1, 30))), 2)
        self.assertEqual(len(instants(dt.datetime(2026, 11, 2, 1, 30))), 1)

    def test_error_budget_and_missing_data(self):
        def burn(bad, total, objective):
            return None if total == 0 else (bad / total) / (1 - objective)
        self.assertAlmostEqual(burn(5, 1000, .999), 5)
        self.assertIsNone(burn(0, 0, .999))
        self.assertAlmostEqual(1_000_000 * (1 - .999) - 2000, -1000)

    def test_probe_and_eviction_model(self):
        # A deliberately limited decision model, not a Kubernetes simulator.
        def action(started, ready, live):
            if not started:
                return 'startup_pending'
            if not live:
                return 'restart_candidate'
            return 'serve' if ready else 'not_ready'
        self.assertEqual(action(False, False, False), 'startup_pending')
        self.assertEqual(action(True, False, True), 'not_ready')
        self.assertEqual(action(True, False, False), 'restart_candidate')
        self.assertEqual(action(True, True, True), 'serve')
        self.assertFalse(2 - 1 >= 2)  # healthy pod voluntary eviction under minAvailable=2

    def test_recovery_gate_and_coverage(self):
        def done(health, task, ledger, expected, observed):
            return health and task and ledger and expected <= observed
        expected = {1, 2, 3, 4, 5}
        self.assertFalse(done(True, True, True, expected, {1, 2, 4, 5}))
        self.assertFalse(done(True, False, True, expected, expected))
        self.assertTrue(done(True, True, True, expected, expected))


if __name__ == '__main__':
    unittest.main(verbosity=2)
