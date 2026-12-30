import bisect
import json
import math
import random
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
from pyproj import Transformer
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, recall_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression


class Contracts(unittest.TestCase):
    def test_merge_grain(self):
        orders = pd.DataFrame({'id': [1, 2], 'amount': [100, 200]})
        items = pd.DataFrame({'id': [1, 1, 2]})
        self.assertEqual(orders.amount.sum(), 300)
        self.assertEqual(orders.merge(items, on='id').amount.sum(), 400)
        with self.assertRaises(pd.errors.MergeError):
            orders.merge(items, on='id', validate='one_to_one')
        self.assertEqual(items.merge(orders, on='id', validate='many_to_one').shape[0], 3)

    def test_ml_split_and_baseline(self):
        train = np.array([[0.], [1.], [2.], [3.]])
        pipeline = make_pipeline(StandardScaler(), LogisticRegression())
        pipeline.fit(train, [0, 0, 1, 1])
        pipeline.predict(np.array([[100.], [101.]]))
        self.assertEqual(pipeline.named_steps['standardscaler'].mean_[0], 1.5)
        y = np.array([0] * 990 + [1] * 10)
        x = np.zeros((1000, 1))
        predictions = DummyClassifier(strategy='most_frequent').fit(x, y).predict(x)
        self.assertEqual(accuracy_score(y, predictions), .99)
        self.assertEqual(recall_score(y, predictions), 0)

    def test_image_geometry(self):
        image = np.full((480, 640, 3), 255, dtype=np.uint8)
        padded = cv2.copyMakeBorder(image, 80, 80, 0, 0, cv2.BORDER_CONSTANT, value=(0, 0, 0))
        self.assertEqual(padded.shape, (640, 640, 3))
        self.assertEqual(padded[79, 100].tolist(), [0, 0, 0])
        self.assertTrue(np.array_equal(padded[80:560], image))
        self.assertEqual(100 - 80, 20)

    def test_media_timeline(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = str(Path(tmp) / 'sample.mkv')
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=c=blue:s=64x48:r=10:d=1', '-c:v', 'ffv1', output], check=True, timeout=20)
            info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', output], timeout=10))
            stream = info['streams'][0]
            self.assertEqual((stream['width'], stream['height']), (64, 48))
            self.assertAlmostEqual(float(info['format']['duration']), 1., places=2)
            subprocess.run(['ffmpeg', '-v', 'error', '-i', output, '-f', 'null', '-'], check=True, timeout=20)

    def test_lower_bound(self):
        def lower_bound(values, target):
            lo, hi = 0, len(values)
            while lo < hi:
                mid = (lo + hi) // 2
                if values[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid
            return lo
        rng = random.Random(12)
        for _ in range(200):
            values = sorted(rng.randrange(-10, 11) for _ in range(rng.randrange(30)))
            target = rng.randrange(-12, 13)
            self.assertEqual(lower_bound(values, target), bisect.bisect_left(values, target))

    def test_geo_roundtrip(self):
        forward = Transformer.from_crs('EPSG:4326', 'EPSG:3857', always_xy=True)
        inverse = Transformer.from_crs('EPSG:3857', 'EPSG:4326', always_xy=True)
        lon, lat = 120., 35.
        x, y = forward.transform(lon, lat)
        self.assertTrue(math.isfinite(x) and math.isfinite(y))
        self.assertTrue(np.allclose(inverse.transform(x, y), (lon, lat)))

    def test_literal_matching(self):
        literal = 'a.b[1]'
        pattern = re.escape(literal)
        self.assertIsNotNone(re.fullmatch(pattern, literal))
        self.assertIsNone(re.fullmatch(pattern, 'axb1'))
        self.assertIsNone(re.fullmatch(pattern, literal + '\n'))

    def test_git_bisect(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(['git', '-C', tmp, *args], text=True, stderr=subprocess.STDOUT, timeout=10).strip()
            git('init', '-q')
            git('config', 'user.name', 'Fixture')
            git('config', 'user.email', 'fixture@example.invalid')
            commits = []
            for i in range(5):
                (root / 'state').write_text('good' if i < 3 else 'bad')
                (root / 'version').write_text(str(i))
                git('add', '.')
                git('commit', '-qm', str(i))
                commits.append(git('rev-parse', 'HEAD'))
            git('bisect', 'start', commits[-1], commits[0])
            for _ in range(6):
                result = git('bisect', (root / 'state').read_text())
                if 'first bad commit' in result:
                    self.assertIn(commits[3], result)
                    break
            else:
                self.fail('bisect did not terminate')
            git('bisect', 'reset')
            self.assertEqual(git('rev-parse', 'HEAD'), commits[-1])

    def test_evidence_and_units(self):
        self.assertAlmostEqual((.12 - .10) / .10, .20)
        self.assertAlmostEqual(.12 - .10, .02)
        evidence = {'doc-a'}
        def grounded(citations, abstain):
            return not citations if abstain else bool(citations) and set(citations) <= evidence
        self.assertTrue(grounded(['doc-a'], False))
        self.assertFalse(grounded(['unknown'], False))
        self.assertTrue(grounded([], True))


if __name__ == '__main__':
    unittest.main(verbosity=2)
