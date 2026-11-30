"""
B-Roll Asset Fetcher using yt-dlp.
Downloads Creative Commons / Royalty-Free B-roll footage for the editing kit.
"""

import os
import subprocess
import sys

ASSET_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "broll")
os.makedirs(ASSET_DIR, exist_ok=True)

# Curated CC / Royalty-Free B-roll links (Free stock footage)
CURATED_SOURCES = {
    # Dark typing / keyboard coding
    "dark_keyboard_typing.mp4": "https://www.youtube.com/watch?v=kYv_M_E-W8E", # Creative Commons / Free Stock
    # Server room / blinking datacenter lights
    "server_datacenter.mp4": "https://www.youtube.com/watch?v=P2LQuS5Q3gY",
    # Cyber code / digital data streams
    "cyber_code_stream.mp4": "https://www.youtube.com/watch?v=L_LUpnjgPso",
}

YT_DLP = r"C:\Users\BIG BROTHER\AppData\Local\Programs\Python\Python314\Scripts\yt-dlp.exe"

def download_clip(name, url, max_seconds=15):
    dest = os.path.join(ASSET_DIR, name)
    if os.path.exists(dest):
        print(f"[*] Already exists: {name}")
        return

    print(f"[+] Downloading {name} via yt-dlp...")
    cmd = [
        YT_DLP,
        "-f", "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best",
        "--download-sections", f"*00:00-{max_seconds:02d}",
        "--force-keyframes-at-cuts",
        "-o", dest,
        url
    ]
    try:
        subprocess.run(cmd, check=True)
        print(f"[OK] Downloaded: {name}")
    except Exception as e:
        print(f"[!] Error downloading {name}: {e}")

if __name__ == "__main__":
    for name, url in CURATED_SOURCES.items():
        download_clip(name, url)
