"""Renders the diagram sources in tools/ to static/img/ at 2x.

    homelab-architecture.html  ->  homelab-architecture.png  (Homelab page: PVE1 at launch, no longer changes)
    homelab-ecosystem.html     ->  homelab-ecosystem.png     (Ecosystem page: keep this one current)

Needs: pip install playwright, Chrome, and the site's fonts (Plus Jakarta Sans, Inter, JetBrains Mono) installed.
"""
import shutil
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
NAMES = sys.argv[1:] or ["homelab-architecture", "homelab-ecosystem"]
with sync_playwright() as p:
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    browser = p.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1300, "height": 1000}, device_scale_factor=2)
    for name in NAMES:
        page.goto((ROOT / f"tools/{name}.html").as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        page.locator("#shot").screenshot(path=ROOT / f"static/img/{name}.png")
    browser.close()
