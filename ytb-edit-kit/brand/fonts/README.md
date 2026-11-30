# Brand font assets

Place properly licensed local font files here to make HyperFrames builds reproducible offline.

Expected family names from `design.json`:
- Syne (prefer variable WOFF2)
- Plus Jakarta Sans (prefer variable WOFF2)
- Space Mono (regular and bold WOFF2)

Accepted extensions: `.woff2`, `.woff`, `.ttf`, `.otf`. Keep the original font license/OFL file alongside the fonts. Do not commit font files unless their license permits redistribution.

The HyperFrames theme helper copies these files into each generated video's `project/assets/fonts/` folder. Normal builds do not contact Google Fonts. To intentionally populate a font cache while online, set `CINEMATIC_ALLOW_FONT_DOWNLOAD=1` for that build. Once cached, the generated project is self-contained for font loading.
