import http.server


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        charset = self.headers.get("X-Charset", "utf8")
        self.send_response(200)

        # ruleid: vygl.python.stdlib.http-server-header-injection
        self.send_header("Content-Type", "text/html; charset=%s" % charset)

        # ruleid: vygl.python.stdlib.http-server-header-injection
        self.send_header("X-Echo", "v=" + self.path)

        # ruleid: vygl.python.stdlib.http-server-header-injection
        self.send_header("X-Path", f"path={self.path}")

        # ruleid: vygl.python.stdlib.http-server-header-injection
        self.send_header("X-Loc", "/app/{}".format(self.path))

        # safe — constant header value
        # ok: vygl.python.stdlib.http-server-header-injection
        self.send_header("X-Content-Type-Options", "nosniff")

        self.end_headers()
