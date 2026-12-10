#!/usr/bin/env python3
"""Renders tools/share.html to img/share.jpg (2400 x 1260, the og:image) and tools/icon.html to apple-touch-icon.png and
favicon.png, with headless Chrome. Needs network for the font."""
import subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
def shot(page, out, size, scale=2, fragment=""):
    subprocess.run([CHROME, "--headless", "--hide-scrollbars", f"--force-device-scale-factor={scale}",
                    f"--window-size={size[0]},{size[1]}", "--virtual-time-budget=5000", "--allow-file-access-from-files",
                    "--default-background-color=00000000", f"--screenshot={out}", (ROOT / "tools" / page).as_uri() + fragment],
                   check=True, capture_output=True)


with tempfile.TemporaryDirectory() as tmp:
    png = Path(tmp) / "share.png"
    shot("share.html", png, (1200, 630))
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", str(png), "--out", str(ROOT / "img/share.jpg")],
                   check=True, capture_output=True)
shot("icon.html", ROOT / "apple-touch-icon.png", (180, 180), scale=1)
shot("icon.html", ROOT / "favicon.png", (180, 180), scale=1, fragment="#round")
subprocess.run(["sips", "-Z", "64", str(ROOT / "favicon.png")], check=True, capture_output=True)
print("Wrote img/share.jpg, apple-touch-icon.png and favicon.png")
