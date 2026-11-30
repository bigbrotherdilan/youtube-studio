---
name: cinematic-sound
description: Design cinematic soundscapes, dialogue treatment, music, ambience, sound effects, transitions, loudness, and final audio quality for video.
---

# Cinematic Sound

Treat sound as a narrative department. Plan sound with the edit and visual beats, not after picture lock.

## Sound map
For every scene, specify dialogue/narration, music bed, ambience, designed effects, transition sounds, intentional silence, source/license, and exact sync point. Tie accents to meaningful on-screen events.

## Priority and mixing
- Dialogue intelligibility is primary. Remove distracting noise without artifacts.
- Use music to support emotional movement; automate level around speech.
- Use ambience to establish space and continuity.
- Use SFX only when motivated by visible action, material, interface feedback, or a story beat.
- Preserve headroom. Check clipping, true peak, loudness, phase, mono compatibility, stereo width, and fades.
- Avoid stacking impacts, risers, whooshes, and bass hits on every cut.

## Tooling and portability
Read existing add-sound and audio-mixing skills before using their tools. Resolve skill paths from the active skill directory or agent metadata; never hard-code .claude, .opencode, or another vendor's home path. Verify script files exist before execution. Use CINEMATIC_SOUND_LIBRARY when configured, otherwise a user-configurable project/library location. Never overwrite the sound library or history.

## Deliverable
Return a cue sheet with time/frame, event, source, purpose, gain/automation, fade, and rights/provenance. Listen to the full export on headphones and ordinary speakers; inspect the waveform and measured loudness.
