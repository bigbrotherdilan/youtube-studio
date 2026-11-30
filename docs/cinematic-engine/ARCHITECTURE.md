# Cinematic Engine architecture

**Status:** Foundation plus first implementation pass  
**Scope:** Project-level creative and technical orchestration for Remotion + HyperFrames  
**Compatibility:** Antigravity IDE and OpenCode via the shared Agent Skills location

## 1. Design decision

The Cinematic Engine is an orchestration layer above the existing toolkits, not a replacement editor and not a third rendering engine.

It coordinates:
- story intent and retention;
- shot design and visual continuity;
- camera, motion, and 3D scene direction;
- VFX and compositing choices;
- sound design and editorial rhythm;
- engine routing;
- rendering and quality assurance.

## 2. Existing systems retained

| System | Responsibility | Policy |
|---|---|---|
| Remotion app (`src/`) | React compositions and frame-driven scenes | Keep as a first-class engine |
| HyperFrames toolkit (`ytb-edit-kit/tools/edit_kit/`) | Shot-plan-driven HTML/video composition | Keep as a first-class engine |
| Three.js / R3F / Drei | 3D scene construction | Use where scene depth or interaction benefits |
| GSAP / Theatre.js | Motion and keyframe choreography | Use only where they improve authoring/control |
| Rive | Vector/UI animation | Use for suitable designed assets |
| FFmpeg | Media inspection, transforms, audio processing, muxing | Keep explicit and testable |
| Existing `.opencode/skills/` | Existing specialist knowledge | Reuse; do not fork wholesale |

The package manifest declares the core packages above, but runtime availability and peer compatibility must be checked from the lockfile and local install before use.

## 3. Shared skill architecture

Canonical skill entry:
`.agents/skills/cinematic-engine/SKILL.md`

References:
- `references/engine-routing.md`
- `references/shot-design.md`
- `references/sound-design.md`
- `references/quality-gates.md`
- `references/production-workflow.md`

This path is project-local and is discovered by Antigravity IDE and OpenCode. OpenCode's existing `.opencode/skills/` remains intact and takes precedence if a duplicate skill ID exists; this new ID is intentionally unique.

## 4. Production flow

```text
Brief + approved script
        |
        v
Research / factual verification
        |
        v
Story beats + retention map
        |
        v
Shot cards + visual continuity
        |
        v
Engine selection (Remotion / HyperFrames / Hybrid)
        |
        v
Representative proof shot
        |
        v
Full edit + sound design
        |
        v
Render + visual/audio/technical QA
        |
        v
Reviewed master + report
```

## 5. Known integration risks to address in later implementation

1. Root Remotion composition styling and the editing-kit brand tokens are not yet a shared design system.
2. HyperFrames shot-kind documentation describes primarily 16:9 layouts; vertical layouts need explicit validation and reusable vertical templates.
3. Render-time font downloads can compromise offline reproducibility.
4. Existing QA tooling should be verified as an enforceable gate, not assumed to fail builds on every critical defect.
5. Existing storyboard generation/cleanup behavior needs path validation before any automated cleanup workflow.
6. The hybrid pipeline needs a documented, tested interchange format and frame-accurate timing contract before being used in production.

These are tracked risks, not changes made in this foundation commit.

## 7. Non-goals of this foundation

- No package upgrades or installs.
- No edits to Remotion compositions.
- No edits to HyperFrames renderer or shot kinds.
- No deletion or migration of existing skills.
- No bulk rendering or generated-media commits.
- No automatic visual restyling of existing videos.

## 8. Next implementation milestones

1. Run local skill discovery in both agents and confirm the director skill is visible.
2. Add a shared design-token adapter only after deciding which visual identity is authoritative for each project type.
3. Add aspect-ratio-aware HyperFrames templates with safe areas and screenshot tests.
4. Make QA checks machine-enforceable and add a compact report artifact.
5. Pin local font assets and add offline-render verification.
6. Build a representative 30–45 second benchmark using both engines, then compare render time, visual quality, maintainability, and interchange cost.
