# Production workflow and project conventions

## Repository map
- Root Remotion app: `src/`, `public/`, `package.json`, `package-lock.json`.
- Research and script toolkit: `youtube-research-skills/`.
- Editing toolkit: `ytb-edit-kit/`.
- Editing brand: `ytb-edit-kit/brand/design.md` and `design.json`.
- HyperFrames implementation: `ytb-edit-kit/tools/edit_kit/`.
- HyperFrames video projects: `ytb-edit-kit/videos/`.
- Existing project skills: `.opencode/skills/`.
- Shared cross-agent skills: `.agents/skills/`.

## Existing workflow (inspect current commands before use)
The root `AGENTS.md` documents:
- Research/script commands run from `youtube-research-skills/`.
- Editing commands run from `ytb-edit-kit/`, not from the repository root.
- New HyperFrames video project entry point: `python tools/edit_kit/new_video.py videos/<name>`.
- Root Remotion render command: `npm run render`.

Do not assume these commands accept additional flags. Run `--help` or inspect source before use.

## Project organization for a new film
Prefer the established structure and naming conventions. Keep:
- source media in an explicit source/assets location;
- approved script and research notes versioned separately;
- timing/shot plan in machine-readable form;
- generated storyboards and renders in the project's output folders;
- audio stems and final mix clearly named;
- a README or project note documenting engine, format, fps, resolution, and render commands.

Do not invent a parallel project layout if an existing project already provides one.

## Visual identity
Read the editing brand files before every new visual system. Current documented direction includes a dark obsidian base, amber accent, and Syne / Plus Jakarta Sans / Space Mono typography. Treat these as the existing editing-kit identity, not a universal mandate for every channel or project. Do not silently apply these tokens to the root Remotion app; first decide whether the project needs a shared token contract or intentionally separate visual identities.

## Fonts and reproducibility
Avoid relying on an internet connection during render. Prefer locally available, licensed font files with documented versions and a deterministic fallback. If a tool downloads fonts automatically, verify cache behavior and ensure the render remains reproducible offline.

## Output discipline
- Keep generated video files out of source folders unless the current project convention explicitly stores them there.
- Do not commit large video outputs by default.
- Use deterministic output names and avoid overwriting an existing render without confirming its purpose.
- Store small preview artifacts and QA reports where they can be reviewed.
