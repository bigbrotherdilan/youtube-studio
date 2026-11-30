from kokoro_onnx import Kokoro
import soundfile as sf
import os

model_path = os.path.abspath("kokoro_models/kokoro-v1.0.onnx")
voices_path = os.path.abspath("kokoro_models/voices-v1.0.bin")

kokoro = Kokoro(model_path, voices_path)
voices = kokoro.get_voices()
print(f"Total Kokoro voices loaded: {len(voices)}")
print(f"Sample voices: {voices[:8]}")

text = "It feels like magic. Doesn't it? You open a fresh browser window. You type one casual sentence. You hit enter."
samples, sample_rate = kokoro.create(text, voice="am_adam", speed=1.0, lang="en-us")

out_file = "test_kokoro.wav"
sf.write(out_file, samples, sample_rate)
print(f"Generated test audio at: {out_file} (duration: {len(samples)/sample_rate:.2f}s)")
