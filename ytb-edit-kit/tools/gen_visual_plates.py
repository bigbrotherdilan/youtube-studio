"""
Generates high-contrast 1920x1080 dark-mode documentary visual plates using Pillow.
Used for `screen` / `full` shots when stock B-roll or external image gen is unavailable.
"""

import os
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = os.path.abspath("ytb-edit-kit/videos/01_test_60s/assets/screens")
os.makedirs(OUT_DIR, exist_ok=True)

BG = (11, 13, 17)
AMBER = (255, 184, 0)
CRIMSON = (255, 59, 48)
WHITE = (248, 249, 250)
DIM = (60, 68, 82)

try:
    FONT_MONO = ImageFont.truetype("consola.ttf", 22)
    FONT_BIG = ImageFont.truetype("arialbd.ttf", 72)
except OSError:
    FONT_MONO = ImageFont.load_default()
    FONT_BIG = ImageFont.load_default()


def add_glow_orb(img, center, radius, color, alpha=60):
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(overlay)
    dr.ellipse([center[0]-radius, center[1]-radius, center[0]+radius, center[1]+radius], fill=(*color, alpha))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius // 2))
    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")


def make_code_cascade():
    img = Image.new("RGB", (1920, 1080), BG)
    img = add_glow_orb(img, (1500, 300), 500, AMBER, 45)
    dr = ImageDraw.Draw(img)
    lines = [
        "import { createClient } from '@supabase/supabase-js';",
        "export async function authenticateUser(token: string) {",
        "  const session = await db.sessions.verify(token);",
        "  if (!session) throw new UnauthorizedError('Invalid token');",
        "  return await stripe.customers.retrieve(session.customerId);",
        "}",
        "// Generating 400 lines of SaaS boilerplate...",
        "const dashboardMetrics = await aggregateRevenueStreams(orgId);",
    ]
    random.seed(42)
    y = 60
    for i in range(36):
        line = lines[i % len(lines)]
        color = AMBER if "Generating" in line or "export" in line else (140, 155, 175)
        dr.text((120 + (i % 3) * 18, y), f"{i+1:03d}  {line}", fill=color, font=FONT_MONO)
        y += 28
    img.save(os.path.join(OUT_DIR, "code_cascade.png"))


def make_error_crash():
    img = Image.new("RGB", (1920, 1080), BG)
    img = add_glow_orb(img, (960, 540), 650, CRIMSON, 55)
    dr = ImageDraw.Draw(img)
    # Subtle grid
    for x in range(0, 1920, 80):
        dr.line([(x, 0), (x, 1080)], fill=(22, 26, 34), width=1)
    for y in range(0, 1080, 80):
        dr.line([(0, y), (1920, y)], fill=(22, 26, 34), width=1)

    errs = [
        "FATAL: Unhandled Exception: Invariant Violation: Minified React error #310",
        "TypeError: Cannot read properties of undefined (reading 'user_id')",
        "ERR_CONNECTION_REFUSED: Postgres pool exhausted (max=20)",
        "StripeWebhookError: Signature verification failed at line 412",
        "CRITICAL: Deprecated dependency 'auth-legacy@0.4.1' failed to resolve",
    ]
    y = 180
    for i in range(18):
        e = errs[i % len(errs)]
        dr.text((140, y), f"[02:04:{10+i:02d}]  {e}", fill=CRIMSON if i % 2 == 0 else (200, 120, 120), font=FONT_MONO)
        y += 40
    img.save(os.path.join(OUT_DIR, "error_crash_2am.png"))


def make_puzzle_shatter():
    img = Image.new("RGB", (1920, 1080), BG)
    img = add_glow_orb(img, (960, 540), 500, AMBER, 40)
    img = add_glow_orb(img, (1100, 600), 350, CRIMSON, 35)
    dr = ImageDraw.Draw(img)
    random.seed(99)
    # Scattered disconnected geometric shards
    for _ in range(95):
        cx = random.randint(200, 1720)
        cy = random.randint(150, 930)
        w = random.randint(35, 110)
        h = random.randint(25, 80)
        col = AMBER if random.random() < 0.25 else (CRIMSON if random.random() < 0.2 else DIM)
        dr.rectangle([cx, cy, cx + w, cy + h], outline=col, width=2)
    img.save(os.path.join(OUT_DIR, "puzzle_shatter.png"))


if __name__ == "__main__":
    make_code_cascade()
    make_error_crash()
    make_puzzle_shatter()
    print("[OK] Generated 3 custom dark-mode visual plates in", OUT_DIR)
