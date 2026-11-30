---
name: visual-continuity
description: Maintain visual, spatial, temporal, brand, prop, UI-state, lighting, and audio continuity across shots and scenes.
---

# Visual Continuity

Continuity protects the viewer's sense of a coherent world. Track recurring subjects and elements across the entire edit.

## Continuity ledger
For each recurring subject or scene, record:
- Position, scale, orientation, screen direction, and movement state.
- Camera axis, lens/perspective, focal hierarchy, and shot progression.
- Lighting direction, color temperature, contrast, and shadow direction.
- Props, wardrobe, device details, and object state.
- Interface layout, cursor position, selected controls, data values, and window state.
- Palette, typography, graphic rules, and recurring visual motifs.
- Room tone, ambience, music state, reverb, and audio perspective.

## Review process
Inspect adjacent shots and scene boundaries in the rendered output. Check for jumps in screen direction, object position, scale, lighting, color, interface state, audio perspective, and timing. Distinguish intentional discontinuity from accidental mismatch.

## Brand continuity
Read brand/design.md and brand/design.json. Use the same source-of-truth tokens in both engines. Flag missing local fonts and fallback substitution. Never silently introduce a new accent color, typeface, logo treatment, or graphic style.

## Deliverable
Maintain a concise continuity report listing issue, severity, affected shot IDs, suggested correction, and whether the change has been verified in a new render.
