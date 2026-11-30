# Recolours the kit's built-in look to the creator's brand/design.json.
# The kit is written in one reference palette (a warm light page, dark ink, a gold accent, white cards);
# every colour of that palette is moved to the creator's own: page -> background, ink -> text, gold -> accent.
# Real-app chrome (dark code windows, chat apps) and signal colours (red = wrong, green = ok) stay as they are.
import json, pathlib, re, os, hashlib

REF_BG, REF_INK, REF_AC = (0xF5, 0xF4, 0xEE), (0x1F, 0x1E, 0x1D), (0xF2, 0xC2, 0x00)
# neutrals of the reference page (between page and ink) -> placed on the creator's page->text line
PAGE = ["F5F4EE", "EFECE4", "F1EEE6", "E7E3D8", "E3DFD4", "E4E1D8", "ECE9E1", "DAD6CB", "CFCBC0", "73726C", "A3A199", "4A4945", "1F1E1D"]
CARDS = ["FFFFFF", "FFF"]
# shades of the reference gold -> the same shade of the creator's accent
GOLDS = {"F2C200": 0.0, "EDE62A": 0.12, "E8B000": -0.08, "C99A00": -0.18, "B98500": -0.25, "FBF0CC": 0.8}

def _rgb(h):
    h = h.lstrip("#")
    if len(h) == 3: h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _hex(c): return "#%02X%02X%02X" % tuple(max(0, min(255, round(x))) for x in c)
def _mix(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
def _lum(c): return (.2126 * c[0] + .7152 * c[1] + .0722 * c[2]) / 255

# used when there's no brand/design.json yet: a clean neutral look (off-white page, near-black text, one blue accent)
NEUTRAL = {"background": "#F6F6F4", "text": "#141414", "accent": "#2563EB",
           "font_title": "Inter Black", "font_body": "Inter Bold", "font_mono": "JetBrains Mono"}

class Theme:
    def __init__(self, root):
        f = pathlib.Path(root) / "brand" / "design.json"
        d = json.loads(f.read_text(encoding="utf8")) if f.exists() else {}
        self.found = bool(d)
        if not d: d = NEUTRAL
        self.bg, self.ink, self.ac = _rgb(d.get("background", "#F5F4EE")), _rgb(d.get("text", "#1F1E1D")), _rgb(d.get("accent", "#F2C200"))
        self.light = _lum(self.bg) > .5
        self.font_title = d.get("font_title", "Montserrat Black")
        self.font_body = d.get("font_body", "Montserrat Bold")
        self.font_mono = d.get("font_mono", "JetBrains Mono")
        self.map = {}
        span = sum((a - b) ** 2 for a, b in zip(REF_INK, REF_BG)) ** .5
        for h in PAGE:   # where the colour sits between the reference page (0) and ink (1)
            c = _rgb(h); k = sum((x - y) * (z - y) for x, y, z in zip(c, REF_BG, REF_INK)) / span ** 2
            self.map[h] = _hex(_mix(self.bg, self.ink, max(0.0, min(1.0, k))))
        card = (255, 255, 255) if self.light else _mix(self.bg, self.ink, .08)
        for h in CARDS: self.map[h] = _hex(card)
        for h, k in GOLDS.items():
            self.map[h] = _hex(_mix(self.ac, (255, 255, 255), k) if k > 0 else _mix(self.ac, (0, 0, 0), -k))
            if h == "FBF0CC": self.map[h] = _hex(_mix(self.bg, self.ac, .25))
        self.rgba = {REF_INK: self.ink, REF_AC: self.ac}

    def family(self, name):   # "Montserrat Black" -> "Montserrat"
        w = {"thin", "light", "regular", "medium", "semibold", "bold", "extrabold", "black"}
        p = name.split(); return " ".join(p[:-1]) if len(p) > 1 and p[-1].lower() in w else name

    def apply(self, text):
        def hx(m):
            h = m.group(1).upper(); return self.map.get(h, m.group(0))
        text = re.sub(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b", hx, text)
        def rg(m):
            c = tuple(int(x) for x in m.group(1).split(",")); new = self.rgba.get(c)
            return f"rgba({new[0]},{new[1]},{new[2]},{m.group(2)})" if new else m.group(0)
        text = re.sub(r"rgba\(\s*(\d+\s*,\s*\d+\s*,\s*\d+)\s*,\s*([\d.]+)\s*\)", lambda m: rg(m) if m else m, text)
        title, mono = self.family(self.font_title), self.family(self.font_mono)
        return text.replace('"Montserrat"', f'"{title}"').replace('"JetBrains Mono"', f'"{mono}"')

    def font_link(self):
        """No remote stylesheet links: renders must not depend on network font loading."""
        return ""

    def font_css(self, project_dir):
        """Use local font assets first. Network downloads are opt-in and cached per video project.

        Put licensed WOFF2/WOFF/TTF/OTF files in ytb-edit-kit/brand/fonts or
        <video-project>/assets/fonts. Set CINEMATIC_ALLOW_FONT_DOWNLOAD=1 only
        when intentionally populating a cache while online. Normal builds are offline.
        """
        import shutil
        import urllib.request

        project_dir = pathlib.Path(project_dir)
        fdir = project_dir / "assets" / "fonts"
        fdir.mkdir(parents=True, exist_ok=True)
        kit_root = pathlib.Path(__file__).resolve().parents[2]
        shared_dirs = [
            kit_root / "brand" / "fonts",
            kit_root / "assets" / "fonts",
        ]
        families = list(dict.fromkeys([
            self.family(self.font_title),
            self.family(self.font_body),
            self.family(self.font_mono),
        ]))

        def slug(value):
            return re.sub(r"[^a-z0-9]+", "", value.lower())

        # Copy approved shared fonts into the project's own cache so generated
        # HTML remains self-contained when moved or rendered offline.
        for source_dir in shared_dirs:
            if not source_dir.is_dir():
                continue
            for source in source_dir.iterdir():
                if source.suffix.lower() not in {".woff2", ".woff", ".ttf", ".otf"}:
                    continue
                target = fdir / source.name
                if not target.exists():
                    shutil.copy2(source, target)

        # Existing project-local cache is always preferred. Network is strictly opt-in.
        if os.environ.get("CINEMATIC_ALLOW_FONT_DOWNLOAD") == "1":
            ua = "Mozilla/5.0 (compatible; CinematicEngineFontCache/1.0)"
            for family in families:
                css_text = None
                url = (
                    "https://fonts.googleapis.com/css2?family="
                    + family.replace(" ", "+")
                    + ":wght@400;500;600;700;800;900&display=swap"
                )
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": ua})
                    with urllib.request.urlopen(req, timeout=8) as response:
                        css_text = response.read().decode("utf-8")
                except Exception:
                    continue
                if not css_text:
                    continue

                def save_font(match):
                    remote = match.group(1)
                    suffix = pathlib.PurePosixPath(remote.split("?", 1)[0]).suffix or ".woff2"
                    name = re.sub(r"[^a-zA-Z0-9_-]", "_", family) + "_" + hashlib.sha256(remote.encode("utf-8")).hexdigest()[:10] + suffix
                    destination = fdir / name
                    if not destination.exists():
                        try:
                            request = urllib.request.Request(remote, headers={"User-Agent": ua})
                            with urllib.request.urlopen(request, timeout=10) as response:
                                destination.write_bytes(response.read())
                        except Exception:
                            return match.group(0)
                    return 'url("assets/fonts/' + name + '")'

                local_css = re.sub(r"url\((https://[^)]+)\)", save_font, css_text)
                # Only persist CSS when every remote font URL was rewritten.
                if "https://" not in local_css:
                    cache_css = fdir / (re.sub(r"[^a-zA-Z0-9_-]", "_", family) + ".css")
                    cache_css.write_text(local_css, encoding="utf-8")

        css_blocks = []
        for family in families:
            cache_css = fdir / (re.sub(r"[^a-zA-Z0-9_-]", "_", family) + ".css")
            if cache_css.exists():
                css_blocks.append(cache_css.read_text(encoding="utf-8"))
                continue

            family_slug = slug(family)
            matches = [
                path for path in fdir.iterdir()
                if path.is_file()
                and path.suffix.lower() in {".woff2", ".woff", ".ttf", ".otf"}
                and family_slug in slug(path.stem)
            ]
            if not matches:
                # System fallback is deterministic and avoids remote font requests.
                continue
            faces = []
            for path in sorted(matches):
                weight = "100 900" if "variable" in path.stem.lower() else (700 if "bold" in path.stem.lower() else 400)
                faces.append(
                    "@font-face{font-family:'" + family + "';"
                    "src:url('assets/fonts/" + path.name + "') format('"
                    + {".woff2": "woff2", ".woff": "woff", ".otf": "opentype", ".ttf": "truetype"}[path.suffix.lower()]
                    + "');font-style:normal;font-weight:" + str(weight)
                    + ";font-display:block;}"
                )
            css_blocks.extend(faces)

        return "<style>\n" + "\n".join(css_blocks) + "\n</style>" if css_blocks else ""
