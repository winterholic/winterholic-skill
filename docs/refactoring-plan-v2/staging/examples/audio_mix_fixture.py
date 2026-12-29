"""Synthetic signal comparison, not a listening or loudness test."""
import math
import struct
import tempfile
import wave
from pathlib import Path

RATE = 16000
DURATION = 6


def render(duck):
    samples, background = [], []
    for i in range(RATE * DURATION):
        t = i / RATE
        envelope = max(0.0, min(1.0, (t - 2) / 0.15, (4 - t) / 0.15))
        base = 0.30 * math.sin(2 * math.pi * 220 * t)
        cue = 0.25 * envelope * math.sin(2 * math.pi * 660 * t)
        bed = base * (1 - 0.75 * envelope) if duck else base
        samples.append(bed + cue)
        background.append(bed)
    return samples, background


def rms(values):
    return math.sqrt(sum(x*x for x in values) / len(values))


def write_wave(path, samples):
    assert max(map(abs, samples)) < 1
    with wave.open(str(path), 'wb') as out:
        out.setparams((1, 2, RATE, len(samples), 'NONE', 'not compressed'))
        out.writeframes(b''.join(struct.pack('<h', round(x*32767)) for x in samples))
    with wave.open(str(path), 'rb') as inp:
        assert inp.getnframes() == RATE * DURATION
        assert inp.getframerate() == RATE and inp.getnchannels() == 1


def main():
    a, ab = render(False)
    b, bb = render(True)
    span = slice(int(2.2*RATE), int(3.8*RATE))
    ratio = rms(bb[span]) / rms(ab[span])
    assert abs(ratio - 0.25) < 1e-8
    assert a[:RATE] == b[:RATE]
    with tempfile.TemporaryDirectory() as tmp:
        write_wave(Path(tmp)/'plain.wav', a)
        write_wave(Path(tmp)/'ducked.wav', b)
    print(f'PASS audio: {len(a)} samples per mix; event bed RMS ratio={ratio:.3f}; sample peaks={max(map(abs,a)):.3f}/{max(map(abs,b)):.3f}')
    print('NOT_RUN: listening, true peak, LUFS, subjective clarity')


if __name__ == '__main__':
    main()
