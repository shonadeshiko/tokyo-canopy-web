"""PMTiles の確認用ローカルサーバ(HTTP Range 対応)。使い方: serve.py <フォルダ> <ポート>"""
import os
import re
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT, PORT = sys.argv[1], int(sys.argv[2])
os.chdir(ROOT)


class H(SimpleHTTPRequestHandler):
    def do_GET(self):
        m = re.match(r"bytes=(\d+)-(\d*)", self.headers.get("Range", ""))
        path = self.translate_path(self.path)
        if not m or not os.path.isfile(path):
            return super().do_GET()
        size = os.path.getsize(path)
        a = int(m[1])
        b = min(int(m[2]) if m[2] else size - 1, size - 1)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(path))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Range", f"bytes {a}-{b}/{size}")
        self.send_header("Content-Length", str(b - a + 1))
        self.end_headers()
        with open(path, "rb") as f:
            f.seek(a)
            self.wfile.write(f.read(b - a + 1))


ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
