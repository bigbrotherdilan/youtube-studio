# YouTube studio

This project is a YouTube content studio. Two sibling toolkits do the work; run their commands from their own folders, not from the project root:
- `youtube-research-skills/` for research, scripts and strategy (`python tools/yt.py transcript <url>`). Its `brand/`, `research/` and `tools/` paths are relative to that folder.
- `ytb-edit-kit/` for editing in code (`python tools/edit_kit/new_video.py videos/<name>`). Its `brand/design.md`, `sfx/` and `videos/` paths are relative to that folder.

Skills are installed in `.opencode/skills/` and cover research, hooks, scripts, storytelling, thumbnails/titles, retention, code editing, Shorts, sound design and virality. The shared cross-agent Cinematic Engine coordinator lives at `.agents/skills/cinematic-engine/SKILL.md`. The standalone specialist skills live in `.agents/skills/`: `cinematic-director`, `story-retention`, `camera-cinematography`, `motion-graphics`, `three-dimensional-animation`, `advanced-vfx`, `cinematic-sound`, `documentary-editing`, `visual-continuity`, and `cinematic-qa`. Read the coordinator for end-to-end production; invoke the relevant specialist skill for focused work.

## Rules

- Read `youtube-research-skills/CLAUDE.md` and `youtube-research-skills/brand/about_me/` before strategy, scripts or research reports. If `about_me/` is empty, run the `about-me` skill first.
- Read `ytb-edit-kit/brand/design.md` before any visual or edit. Use `ytb-edit-kit/brand/design.json` as the source of truth for palette and font-family tokens across engines. On-screen text uses the creator's exact script words. Suggest the `design-system` skill if no design system exists.\n- For Remotion work, use the shared tokens in `src/brand.js` and motion primitives in `src/CinematicMotion.jsx`; do not reintroduce hard-coded brand colors or generic fonts.\n- Keep rendering deterministic: prefer local assets and cached fonts; never add remote CDN/font dependencies to a generated composition without explicit approval.
- Never invent numbers or facts. Ask with option questions when unsure; put the recommended answer first.
- The creator's own lines stay theirs: fix grammar only, never silently rewrite their wording.
- Other creators' videos may be studied for ideas and structure; never copy their wording or clips.
- The YouTube API key, if any, lives only in `youtube-research-skills/tools/.env`. Never print or paste it.

## Rendering

- Remotion 4 and `hyperframes` are installed in this project; render with `npm run render`.
- FFmpeg is on PATH. Python 3.14 has `yt-dlp`, `faster-whisper`, google-api-python-client and numpy installed.
