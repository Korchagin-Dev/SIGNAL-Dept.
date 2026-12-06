from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import os
import urllib.parse


class Handler(SimpleHTTPRequestHandler):
    extensions_map = {
        "": "application/octet-stream",
        ".html": "text/html; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".js": "text/javascript; charset=utf-8",
        ".svg": "image/svg+xml",
        ".xml": "application/xml; charset=utf-8",
        ".txt": "text/plain; charset=utf-8",
    }

    def end_headers(self):
        if self.path.endswith(".js") or self.path.endswith(".css") or self.path.endswith(".html") or self.path.endswith("/"):
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        super().end_headers()

    def do_GET(self):
        self._serve()

    def do_HEAD(self):
        self._serve(send_body=False)

    def _serve(self, send_body=True):
        path = urllib.parse.unquote(urllib.parse.urlparse(self.path).path)
        if path == "/":
            path = "/index.html"
        elif path.endswith("/"):
            path += "index.html"
        if path.startswith("/"):
            path = path[1:]
        if ".." in path.split("/"):
            self.send_error(404)
            return
        allowed = (
            path == "index.html"
            or path == "404.html"
            or path == "llms.txt"
            or path == "robots.txt"
            or path == "sitemap.xml"
            or path.startswith("assets/")
            or path.startswith("ru/")
            or path.startswith("en/")
            or path.startswith("de/")
            or path.startswith("zh-hans/")
            or path.startswith("sozdanie-sajtov/")
            or path.startswith("leniding/")
            or path.startswith("mnogostranichnyj-sajt/")
            or path.startswith("cases/")
            or path.startswith("blog/")
            or path.startswith("datenschutzerklarung/")
            or path.startswith("impressum/")
            or path.startswith("cookies/")
        )
        if not allowed:
            self.send_error(404)
            return
        self.path = "/" + path
        if send_body:
            super().do_GET()
        else:
            super().do_HEAD()

    def send_error(self, code, message=None, explain=None):
        if code == 404:
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            try:
                with open("404.html", "rb") as page:
                    self.wfile.write(page.read())
            except FileNotFoundError:
                self.wfile.write(b"Not found")
            return
        super().send_error(code, message, explain)


port = int(os.environ.get("PORT", "4175"))
ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
