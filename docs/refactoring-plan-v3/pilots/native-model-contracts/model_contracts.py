"""Synthetic CPU inference and local artifact activation; no production model or mobile runtime."""
import hashlib
import io
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import time
import unittest
import warnings
import torch
from torch import nn


def digest(data):
    return hashlib.sha256(data).hexdigest()


def activate(root, blob, expected):
    # expected digest must be from a separately authenticated source in production.
    if digest(blob) != expected:
        raise ValueError('digest mismatch')
    target = root / expected
    with target.open('xb') as f:
        f.write(blob)
        f.flush()
        os.fsync(f.fileno())
    tmp = root / 'active.tmp'
    tmp.write_text(expected, encoding='ascii')
    os.replace(tmp, root / 'active')


def serialized(model):
    stream = io.BytesIO()
    torch.save(model.state_dict(), stream)
    return stream.getvalue()


class Contracts(unittest.TestCase):
    def test_inference_quant(self):
        torch.manual_seed(42)
        torch.set_num_threads(1)
        torch.backends.quantized.engine = 'x86'
        model = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 16)).eval()
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', DeprecationWarning)
            quant = torch.ao.quantization.quantize_dynamic(model, {nn.Linear}, dtype=torch.qint8)
        self.assertEqual(quant[0].weight().dtype, torch.qint8)
        x = torch.randn(128, 64)
        with torch.inference_mode():
            baseline, compressed = model(x), quant(x)
            self.assertTrue(torch.isfinite(compressed).all())
            similarity = nn.functional.cosine_similarity(baseline, compressed).mean().item()
            agreement = (baseline.argmax(1) == compressed.argmax(1)).float().mean().item()
            error = (baseline - compressed).abs().max().item()
            self.assertGreater(similarity, .99)
            self.assertGreaterEqual(agreement, .90)
            a, b = len(serialized(model)), len(serialized(quant))
            self.assertLess(b, a)
            timings = {}
            for label, m in [('fp32', model), ('int8', quant)]:
                for _ in range(10): m(x[:1])
                samples = []
                for _ in range(50):
                    start = time.perf_counter_ns(); m(x[:1]); samples.append((time.perf_counter_ns()-start)/1000)
                timings[label] = sorted(samples)[24]
        print(json.dumps({'torch': torch.__version__, 'engine': torch.backends.quantized.engine, 'cosine_mean': similarity, 'argmax_agreement': agreement, 'max_abs_error': error, 'serialized_bytes': [a,b], 'lower_median_us_batch1': timings}))
    def test_activation_rejection(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            first = b'original synthetic artifact'
            activate(root, first, digest(first))
            second = b'new synthetic artifact'
            with self.assertRaises(ValueError): activate(root, second+b'corrupt', digest(second))
            self.assertEqual((root/'active').read_text(), digest(first))
            self.assertEqual((root/digest(first)).read_bytes(), first)
            activate(root, second, digest(second))
            self.assertEqual((root/'active').read_text(), digest(second))
            self.assertEqual((root/digest(first)).read_bytes(), first)


if __name__ == '__main__':
    unittest.main(verbosity=2)
