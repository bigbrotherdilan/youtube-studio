"""
Humanized Kokoro TTS Generator for ytb-edit-kit.
Supports:
- Voice blending (e.g. "am_michael:0.6,am_fenrir:0.4")
- Dramatic pause tags: <break time="0.8s"/>
- Per-line speed overrides: [speed=0.88]
"""

import os
import re
import argparse
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

MODEL_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "kokoro_models"))
MODEL_PATH = os.path.join(MODEL_DIR, "kokoro-v1.0.onnx")
VOICES_PATH = os.path.join(MODEL_DIR, "voices-v1.0.bin")


def resolve_voice(kokoro: Kokoro, voice_spec: str):
    """Resolve a single voice name or weighted blend like 'am_michael:0.6,am_fenrir:0.4'."""
    if "," not in voice_spec:
        return voice_spec
    blended = None
    total_w = 0.0
    for part in voice_spec.split(","):
        part = part.strip()
        if ":" in part:
            name, w = part.split(":", 1)
            weight = float(w)
        else:
            name, weight = part, 1.0
        style = kokoro.get_voice_style(name.strip())
        blended = style * weight if blended is None else blended + (style * weight)
        total_w += weight
    return blended / total_w


def synthesize_cadence_script(script_text: str, output_path: str, voice_spec="am_michael:0.6,am_fenrir:0.4", base_speed=0.93, lang="en-us"):
    """Synthesize a cadence-annotated script with real dramatic pauses and per-line pacing."""
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    voice = resolve_voice(kokoro, voice_spec)
    sample_rate = 24000
    audio_chunks = []

    # Split by <break time="Xs"/>
    tokens = re.split(r'(<break\s+time="[\d.]+s"\s*/>)', script_text)

    for token in tokens:
        token = token.strip()
        if not token:
            continue

        # Pause marker
        m_break = re.match(r'<break\s+time="([\d.]+)s"\s*/>', token)
        if m_break:
            pause_sec = float(m_break.group(1))
            audio_chunks.append(np.zeros(int(sample_rate * pause_sec), dtype=np.float32))
            continue

        # Process line-by-line for optional [speed=X]
        for line in token.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            line_speed = base_speed
            m_spd = re.match(r'^\[speed=([\d.]+)\]\s*(.+)$', line)
            if m_spd:
                line_speed = float(m_spd.group(1))
                line = m_spd.group(2).strip()

            samples, sr = kokoro.create(line, voice=voice, speed=line_speed, lang=lang)
            audio_chunks.append(samples.astype(np.float32))
            # Natural micro-breath between sentences (0.18s)
            audio_chunks.append(np.zeros(int(sample_rate * 0.18), dtype=np.float32))

    final_audio = np.concatenate(audio_chunks) if audio_chunks else np.zeros(sample_rate, dtype=np.float32)
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    sf.write(output_path, final_audio, sample_rate)
    dur = len(final_audio) / sample_rate
    print(f"[OK] Humanized voiceover saved: {output_path} ({dur:.2f}s)")
    return output_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Humanized Kokoro TTS Generator")
    parser.add_argument("input_file", help="Path to cadence text file")
    parser.add_argument("output_wav", help="Output audio path (.wav)")
    parser.add_argument("--voice", default="am_michael:0.6,am_fenrir:0.4", help="Voice name or blend")
    parser.add_argument("--speed", type=float, default=0.93, help="Base speaking speed (default 0.93)")
    args = parser.parse_args()

    with open(args.input_file, "r", encoding="utf-8") as f:
        content = f.read()

    synthesize_cadence_script(content, args.output_wav, voice_spec=args.voice, base_speed=args.speed)
