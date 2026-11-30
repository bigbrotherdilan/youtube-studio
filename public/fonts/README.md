# Remotion local fonts

Place licensed local WOFF2 files here for deterministic Remotion rendering:
- `Syne-Variable.woff2`
- `PlusJakartaSans-Variable.woff2`
- `SpaceMono-Regular.woff2`
- `SpaceMono-Bold.woff2`

The CSS references these paths but the font binaries are intentionally not committed by this change. Add the original license/OFL file with any font assets and verify redistribution rights before committing them. If absent, the composition falls back to locally available/system fonts; no remote font request is made.
