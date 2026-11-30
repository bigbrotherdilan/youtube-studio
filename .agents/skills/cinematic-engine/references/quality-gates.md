# Cinematic Engine quality gates

A successful render process is not proof of a successful film. Run the relevant gates and record results.

## Gate 1 — source integrity
- Confirm script version and exact narration wording.
- Confirm every referenced asset exists and can be decoded.
- Record provenance/rights for external media.
- Confirm fonts are available locally or intentionally fetched.
- Confirm no placeholder footage, broken paths, or stale temporary assets remain.

## Gate 2 — story and editorial
- Opening image creates a clear question, surprise, or emotional entry.
- Each beat advances the story or viewer understanding.
- No unsupported claims or misleading visual evidence.
- Pacing has intentional variation; no accidental dead air or unreadable rapid cuts.
- Payoff answers the opening promise.
- Captions and on-screen copy match the approved script.

## Gate 3 — visual
- Inspect the first frame, representative frames from every scene, transitions, and final frame.
- Review both full-frame and final-size readability.
- Check aspect ratio, safe areas, cropping, title/subtitle collisions, and continuity.
- Check black frames, flashes, render artifacts, z-fighting, texture pop-in, and broken masks.
- Check motion blur, depth of field, and postprocessing for legibility and render cost.
- Compare the final result against the project's design files.

## Gate 4 — audio
- Listen to the entire export, not just the first few seconds.
- Check narration intelligibility, music ducking, ambience continuity, SFX timing, clipping, silence, and sync.
- Measure integrated loudness and true peak; report actual measurements.
- Listen on at least two playback contexts when possible.

## Gate 5 — technical export
- Verify exact dimensions, aspect ratio, frame rate, duration, codec, pixel format, and audio stream.
- Confirm expected frame count and no truncated final frame.
- Confirm the output file can be decoded end-to-end.
- Confirm the output path is the intended destination.
- Preserve logs and a compact QA report.

## Gate 6 — final human review
Watch the complete export at normal speed. A storyboard or contact sheet cannot replace full playback. Record any known compromises and do not label unreviewed work final.

## Reporting template

```text
Render: PASS / FAIL
Playback reviewed end-to-end: YES / NO
Visual inspection: PASS / FAIL (notes)
Audio inspection: PASS / FAIL (notes)
Technical export: PASS / FAIL (actual properties)
Script/fact verification: PASS / FAIL
Known limitations:
Files changed:
Commands run:
```

## Safe operation
Before cleanup or regeneration, print and validate the exact output path. Never run recursive deletion on a path derived from unchecked user input. Treat project source, source media, and final renders as protected unless explicitly approved.
