"""
Synthesizes a warm, dark-mode cinematic ambient synth drone for documentary videos.
Designed to sit at -21dB under voiceover so dramatic pauses feel atmospheric and tense.
"""

import os
import argparse
import numpy as np
import soundfile as sf


def generate_dark_drone(output_path: str, duration_sec: float = 75.0, sr: int = 44100):
    t = np.linspace(0, duration_sec, int(sr * duration_sec), endpoint=False, dtype=np.float32)

    # Root D1 (36.71 Hz) + Fifth A1 (55.0 Hz) + Minor Third F2 (87.31 Hz) + Detuned pad
    sub = 0.45 * np.sin(2 * np.pi * 36.71 * t)
    fifth = 0.25 * np.sin(2 * np.pi * 55.00 * t + 0.3 * np.sin(2 * np.pi * 0.08 * t))
    pad_a = 0.15 * np.sin(2 * np.pi * 110.00 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * t))
    pad_b = 0.12 * np.sin(2 * np.pi * 110.35 * t) * (0.6 + 0.4 * np.cos(2 * np.pi * 0.04 * t))
    minor_tension = 0.08 * np.sin(2 * np.pi * 130.81 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.03 * t))

    # Subtle slow breathing LFO
    lfo = 0.78 + 0.22 * np.sin(2 * np.pi * 0.07 * t)
    mix = (sub + fifth + pad_a + pad_b + minor_tension) * lfo

    # Smooth fade in (2.0s) and fade out (3.0s)
    fade_in = int(sr * 2.0)
    fade_out = int(sr * 3.0)
    mix[:fade_in] *= np.linspace(0, 1, fade_in, dtype=np.float32)
    mix[-fade_out:] *= np.linspace(1, 0, fade_out, dtype=np.float32)

    # Normalize safely to -6dB peak (playback volume controlled in composition)
    peak = np.max(np.abs(mix))
    if peak > 0:
        mix = (mix / peak) * 0.5

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    sf.write(output_path, mix, sr)
    print(f"[OK] Dark ambient drone saved: {output_path} ({duration_sec:.1f}s)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", help="Output .wav path")
    parser.add_argument("--duration", type=float, default=75.0)
    args = parser.parse_args()
    generate_dark_drone(args.output, args.duration)
