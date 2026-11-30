# YouTube Studio

Code-based YouTube production studio: Remotion shorts, a HyperFrames edit kit, and a research toolchain.

## Layout

- `src/` — Remotion 4 composition (`VelocityShort`, 1080x1920, 30 fps). Run `npm run studio` to preview, `npm run render` to render to `out/`.
- `public/` — source clips used by the Remotion composition.
- `youtube-research-skills/` — research, hooks, scripts and strategy toolkit. Run its commands from that folder (`python tools/yt.py transcript <url>`).
- `ytb-edit-kit/` — code editing toolkit (HyperFrames). Run its commands from that folder (`python tools/edit_kit/new_video.py videos/<name>`). Brand rules live in `ytb-edit-kit/brand/design.md`.
- `video.md` — production script for "The Illusion of the AI Developer".
- `.opencode/skills/` — installed skills for research, editing, motion, sound, QA and growth.

## Setup

```bash
npm install
npm run studio
npm run render
```

Python dependencies for the sibling toolkits are listed in their own `requirements.txt` files.

## Rules

- The creator's wording is preserved; grammar fixes only.
- Never invent numbers or facts.
- On-screen text uses the creator's exact script words.
- The YouTube API key, if any, stays in `youtube-research-skills/tools/.env` and is never committed.
