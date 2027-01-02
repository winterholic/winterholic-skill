import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


class Contracts(unittest.TestCase):
    def test_letterbox(self):
        scale, pad_y = .5, 40
        box = (50, 60, 150, 140)
        self.assertEqual(tuple((v - (pad_y if i % 2 else 0)) / scale for i, v in enumerate(box)), (100, 40, 300, 200))

    def test_join_grain(self):
        import pandas as pd
        orders = pd.DataFrame({'id': [1, 2], 'amount': [100, 100]})
        items = pd.DataFrame({'id': [1, 1, 2]})
        joined = orders.merge(items, on='id', validate='one_to_many')
        self.assertEqual(joined.amount.sum(), 300)
        self.assertEqual(joined.amount.drop_duplicates().sum(), 100)
        self.assertEqual(orders.amount.sum(), 200)

    def test_group_split(self):
        from sklearn.model_selection import GroupShuffleSplit
        groups = [1, 1, 2, 2, 3, 3, 4, 4]
        train, test = next(GroupShuffleSplit(n_splits=1, test_size=.5, random_state=0).split(groups, groups=groups))
        self.assertFalse({groups[i] for i in train} & {groups[i] for i in test})

    def test_retrieval_conditional_denominator(self):
        retrieved = set(range(8))
        correct = set(range(6)) | {9}
        self.assertEqual(len(correct & retrieved) / len(retrieved), .75)
        self.assertNotEqual(len(correct) / len(retrieved), .75)

    def test_regex_literal_and_fullmatch(self):
        self.assertIsNotNone(re.search(r'^abc$', 'abc\n'))
        self.assertIsNone(re.fullmatch(r'abc', 'abc\n'))
        self.assertEqual(re.sub('x', lambda _: r'\1', 'x'), r'\1')
        self.assertIsNotNone(re.fullmatch(re.escape('a.b'), 'a.b'))

    def test_revision_gap(self):
        applied = 5
        for incoming in [6, 8]:
            if incoming != applied + 1:
                break
            applied = incoming
        self.assertEqual(applied, 6)
        self.assertEqual(incoming, 8)

    def test_aead_aad_contract(self):
        from cryptography.exceptions import InvalidTag
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        import os
        cipher = AESGCM(AESGCM.generate_key(bit_length=128))
        nonce = os.urandom(12)
        blob = cipher.encrypt(nonce, b'synthetic', b'tenant-a')
        self.assertEqual(cipher.decrypt(nonce, blob, b'tenant-a'), b'synthetic')
        with self.assertRaises(InvalidTag):
            cipher.decrypt(nonce, blob, b'tenant-b')

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'ffmpeg missing')
    def test_remux_and_decode(self):
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp)/'source.mkv', Path(tmp)/'output.mp4'
            def run(*args):
                return subprocess.run(args, check=True, capture_output=True, timeout=20).stdout
            run('ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=c=blue:s=64x64:r=10:d=1', '-c:v', 'mpeg4', '-threads', '1', str(src))
            run('ffmpeg', '-v', 'error', '-i', str(src), '-c', 'copy', str(dst))
            info = json.loads(run('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(dst)))
            self.assertEqual(info['streams'][0]['codec_name'], 'mpeg4')
            self.assertAlmostEqual(float(info['format']['duration']), 1, places=1)
            run('ffmpeg', '-v', 'error', '-i', str(dst), '-f', 'null', '-')


if __name__ == '__main__':
    unittest.main()
