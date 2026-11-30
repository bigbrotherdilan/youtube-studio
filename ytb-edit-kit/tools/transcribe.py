# Word-level transcript for tighten.py: words.json = [{start,end,text,words:[{w,s,e}]}]
# usage (inside your audio folder): python <repo>/tools/transcribe.py voice.wav [script.txt]
import json, os, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

audio_path = sys.argv[1]

# Try decoding with ffmpeg, fall back to soundfile if ffmpeg is missing
try:
    src = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', audio_path, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                                       capture_output=True, check=True).stdout, np.float32)
except Exception:
    import soundfile as sf
    data, sr = sf.read(audio_path)
    if len(data.shape) > 1:
        data = data.mean(axis=1) # convert to mono
    if sr != 16000:
        target_len = int(len(data) * 16000 / sr)
        src = np.interp(
            np.linspace(0, len(data), target_len, endpoint=False),
            np.arange(len(data)),
            data
        ).astype(np.float32)
    else:
        src = data.astype(np.float32)

prompt = open(sys.argv[2], encoding='utf8').read()[:800] if len(sys.argv) > 2 else None
model = WhisperModel('small.en', device='cpu', compute_type='int8')
segs, _ = model.transcribe(src, word_timestamps=True, initial_prompt=prompt, vad_filter=False, beam_size=5)
out = []
for s in segs:
    ws = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)} for w in s.words if w.word.strip()]
    if ws: out.append({'start': ws[0]['s'], 'end': ws[-1]['e'], 'text': s.text.strip(), 'words': ws})
json.dump(out, open('words.json', 'w', encoding='utf8'), indent=1)
dur = len(src) / 16000.0
print(len(out), 'segments,', sum(len(s['words']) for s in out), f'words ({dur:.1f}s audio)')
for a, b in zip(out, out[1:]):
    gap = b['start'] - a['end']
    if gap > 4.0:
        print(f"  ! warning: {gap:.1f}s gap ({a['end']:.1f}s -> {b['start']:.1f}s) -- Whisper may have skipped speech; check audio and re-transcribe slice if needed")
if not out:
    print("  ! warning: 0 words transcribed")
elif dur - out[-1]['end'] > 5.0:
    print(f"  ! warning: transcript ends at {out[-1]['end']:.1f}s but audio is {dur:.1f}s -- Whisper may have skipped the end")
