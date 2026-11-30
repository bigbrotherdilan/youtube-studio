---
name: cinematic-qa
description: Perform technical and creative quality assurance on rendered video, including frame inspection, playback, audio, timing, media integrity, aspect ratio, codecs, and release readiness.
---

# Cinematic QA

A successful render command is not proof of a successful video. Inspect the actual output and report exactly what was and was not tested.

## Pre-render gates
- Validate script/shot-plan timing, frame rate, duration, resolution, aspect ratio, and asset references.
- Confirm media files exist, decode, and are within expected bounds.
- Check fonts and scripts are local/cached; identify any remaining network dependencies.
- Confirm no source assets will be overwritten.
- Record engine version, dependencies, render command, and relevant settings.

## Render gates
- Check process exit code and preserve logs.
- Probe the output with ffprobe: duration, dimensions, frame rate, codecs, audio streams, pixel format, and file size.
- Extract representative frames: opening, every scene transition, text-heavy moments, effects-heavy moments, and ending.
- Inspect for black/frozen frames, crop errors, clipped text, missing assets, font fallback, aliasing, jitter, flicker, z-fighting, and unsafe-area violations.
- Listen to the complete audio: dialogue clarity, sync, clipping, true peak, loudness, fades, channel balance, and abrupt endings.
- Watch the full export at intended playback size. Automated checks do not replace viewing/listening.

## Severity
- Blocker: missing/corrupt media, wrong aspect/duration, unreadable critical text, broken sync, clipping, severe visual defect.
- Major: inconsistent branding, distracting continuity break, poor dialogue balance, visible render artifact.
- Minor: small alignment/timing polish, subtle color mismatch, noncritical imperfection.

## Release report
Include file path, render settings, probes, frame-review sample, full-playback status, audio-listening status, issues by severity, fixes, and explicit unverified items. Never claim a test ran if it did not.
