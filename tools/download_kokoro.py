"""
Kokoro Model Downloader with HTTP Range Resume and Retry.
"""

import os
import sys
import time
import requests

MODEL_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "kokoro_models")
os.makedirs(MODEL_DIR, exist_ok=True)

FILES = {
    "kokoro-v1.0.onnx": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx",
    "voices-v1.0.bin": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin"
}

def download_resumable(url, filename, max_retries=10):
    dest = os.path.join(MODEL_DIR, filename)
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    # Check total size with HEAD
    try:
        head = requests.head(url, headers=headers, allow_redirects=True, timeout=15)
        total_size = int(head.headers.get("content-length", 0))
    except Exception as e:
        print(f"Warning: could not get content-length for {filename}: {e}")
        total_size = 0

    retries = 0
    while retries < max_retries:
        existing = os.path.getsize(dest) if os.path.exists(dest) else 0
        if total_size > 0 and existing >= total_size:
            print(f"[OK] {filename} is complete ({existing} bytes).")
            return dest

        req_headers = headers.copy()
        mode = "ab"
        if existing > 0:
            req_headers["Range"] = f"bytes={existing}-"
            print(f"[+] Resuming {filename} from byte {existing}/{total_size}...")
        else:
            mode = "wb"
            print(f"[+] Starting download for {filename} (Total: {total_size} bytes)...")

        try:
            r = requests.get(url, headers=req_headers, stream=True, timeout=30, allow_redirects=True)
            if r.status_code not in (200, 206):
                # If range not supported or error, restart
                mode = "wb"
                existing = 0
                r = requests.get(url, headers=headers, stream=True, timeout=30, allow_redirects=True)

            with open(dest, mode) as f:
                for chunk in r.iter_content(chunk_size=1024 * 512):
                    if chunk:
                        f.write(chunk)
                        existing += len(chunk)
                        if total_size > 0:
                            pct = (existing / total_size) * 100
                            mb = existing / (1024 * 1024)
                            tot_mb = total_size / (1024 * 1024)
                            print(f"{filename}: {pct:.1f}% ({mb:.1f}/{tot_mb:.1f} MB)", end="\r")

            print(f"\n[OK] Successfully downloaded {filename}")
            return dest
        except Exception as e:
            retries += 1
            print(f"\n[!] Network drop ({e}). Retry {retries}/{max_retries} in 3s...")
            time.sleep(3)

    raise RuntimeError(f"Failed to download {filename} after {max_retries} retries.")

if __name__ == "__main__":
    for fname, furl in FILES.items():
        download_resumable(furl, fname)
    print("\n[SUCCESS] Kokoro ONNX model and voices are ready!")
