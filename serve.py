"""Local preview: builds the site, serves it at http://localhost:8000 and rebuilds whenever
you save a file in content/, templates/, static/, site.yml or build.py. Refresh the browser to see changes.

    python serve.py          # Ctrl+C to stop
"""
import functools
import http.server
import importlib
import os
import threading
import time
import traceback
from pathlib import Path

os.environ["BASE_URL"] = ""   # local preview runs at the root, not /personal-portfolio
import build  # noqa: E402  (must come after BASE_URL is set)

ROOT = Path(__file__).parent
WATCH = [ROOT / "content", ROOT / "templates", ROOT / "static", ROOT / "site.yml", ROOT / "build.py"]
PORT = 8000


def snapshot():
    files = []
    for w in WATCH:
        files += [w] if w.is_file() else [p for p in w.rglob("*") if p.is_file()]
    return {str(p): p.stat().st_mtime for p in files}


def rebuild():
    try:
        importlib.reload(build)   # pick up changes to build.py too
        build.main()
    except Exception:
        traceback.print_exc()
        print("Build failed: fix the error above and save again.")


def watch():
    last = snapshot()
    while True:
        time.sleep(1)
        now = snapshot()
        if now != last:
            last = now
            print(time.strftime("%H:%M:%S"), "change detected, rebuilding...")
            rebuild()


if __name__ == "__main__":
    rebuild()
    threading.Thread(target=watch, daemon=True).start()
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def end_headers(self):   # never let the browser show stale CSS/images
            self.send_header("Cache-Control", "no-store")
            super().end_headers()
    handler = functools.partial(Quiet, directory=str(build.OUT))
    print(f"Preview at http://localhost:{PORT}  (Ctrl+C to stop)")
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler).serve_forever()
