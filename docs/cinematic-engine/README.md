# Cinematic Engine

Start with the project-level director skill:

`.agents/skills/cinematic-engine/SKILL.md`

The skill is designed to coordinate—not replace—the existing Remotion app, HyperFrames toolkit, research toolkit, and specialist skills.

Read [ARCHITECTURE.md](./ARCHITECTURE.md) for the system boundary, decisions, known risks, and next milestones.

## Agent discovery

- Antigravity IDE: project skills are discovered from `.agents/skills/<skill-folder>/SKILL.md`.
- OpenCode: `.agents/skills` is a project compatibility source; existing `.opencode/skills` are preserved.

If an agent is already open while these files are added, reload its skills or start a new session.
