"""Preview the page as andrewandjelic.com serves it: /300tdi/ from the repo's web folder, everything else
(styles, fonts, the home page) from the site's own folder, like the Netlify proxy rule does.

    python engine_300tdi/tools/serve_web.py [port]          then open http://localhost:8794/300tdi/
"""
import functools
import http.server
import os
import pathlib
import sys

REPO = pathlib.Path(os.environ.get("ENGINE_REPO", "D:/Coding Projects/300tdi"))
SITE = pathlib.Path(os.environ.get("SITE_DIR", "F:/Coding Projects/andrewandjelic-site/site"))


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        clean = path.split("?", 1)[0].split("#", 1)[0]
        if clean == "/300tdi":
            clean = "/300tdi/"
        if clean.startswith("/300tdi/"):
            rel = clean[len("/300tdi/"):] or "index.html"
            return str(REPO / "web" / rel)
        return str(SITE / clean.lstrip("/"))

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8794
    http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Handler, directory=str(SITE))).serve_forever()
