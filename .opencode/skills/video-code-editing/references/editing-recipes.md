# Editing recipes (tool-agnostic FFmpeg + transcription)

Use these to prepare footage before it enters Remotion/HyperFrames. Verify tools exist (`which ffmpeg ffprobe`), and that you have network if installing anything.

## Probe
```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of json in.mp4
```

## Normalise (constant frame rate, H.264 + AAC, even dimensions)
```bash
ffmpeg -i in.mov -r 30 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart main.mp4
```

## Reframe 16:9 -> 9:16 (centre crop; use a face-tracked x offset if the speaker is off-centre)
```bash
ffmpeg -i main.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy vertical.mp4
```

## Detect silences, then build the keep-list
```bash
ffmpeg -i main.mp4 -af silencedetect=noise=-35dB:d=0.4 -f null - 2>&1 | grep silence_
```
Parse `silence_start` / `silence_end`, invert to speech segments, pad each by 80-120 ms so words are not clipped, and drop segments shorter than ~0.3 s. Cut with a concat filter (re-encode, avoids keyframe drift):
```bash
ffmpeg -i main.mp4 -filter_complex \
"[0:v]trim=0:4.2,setpts=PTS-STARTPTS[v0];[0:a]atrim=0:4.2,asetpts=PTS-STARTPTS[a0]; \
 [0:v]trim=5.1:9.8,setpts=PTS-STARTPTS[v1];[0:a]atrim=5.1:9.8,asetpts=PTS-STARTPTS[a1]; \
 [v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" cut.mp4
```
Always **transcribe after cutting** so caption timestamps match the final timeline. For filler words ("um", "uh", repeated takes) use word-level timestamps from the transcript to choose cut points instead of silence alone.

## Transcribe with word timestamps
Preferred, in order: local `whisper.cpp` / `faster-whisper` / `openai-whisper` (`--word_timestamps True --output_format json`), the HyperFrames `/media-use` skill, Remotion's `@remotion/install-whisper-cpp`. Normalise to:
```json
[{"text":"Hello","start":0.12,"end":0.45}, ...]
```
Group into caption pages: break at punctuation, max 3-4 words or ~18 characters on vertical video, max duration ~1.5 s per page.

## Audio
```bash
# loudness-normalise voice to ~-16 LUFS
ffmpeg -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v copy out.mp4
# duck music under voice (sidechain)
ffmpeg -i voice.wav -i music.mp3 -filter_complex "[1:a][0:a]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=400[m];[0:a][m]amix=inputs=2:duration=first" mix.wav
```

## Screen recordings
Zoom to the action: animate `scale` + `translate` toward the cursor/click region over 0.5-0.8 s with ease-in-out, hold, then ease back. Add a click ripple and a subtle drop shadow/rounded corners on the recording so it reads as a framed device. Speed up dead sections 4-8x with a visible "2x" badge.

## B-roll and overlays
Cut away on a noun or number the speaker says; hold 1.5-3 s; keep the voice track continuous underneath. Use screenshots with a slow 100->108% push, logos on a clean card, stats as animated counters.

## Final QA checklist
- [ ] Duration, resolution, fps match the brief (`ffprobe`)
- [ ] First frame is not black, last frame is intentional (end card or clean cut)
- [ ] Captions never cross safe areas, no overlap with graphics, no mis-transcribed names (check proper nouns)
- [ ] Audio levels consistent, no clipping, music not competing with voice
- [ ] Sampled stills at start, middle, every graphic, and end have been looked at
