import http.server
import socketserver
import wsgiref.simple_server


def serve_cgi():
    # ruleid: vygl.python.stdlib.http-server-bind-all-or-cgi
    handler = http.server.CGIHTTPRequestHandler
    return http.server.HTTPServer(("127.0.0.1", 8000), handler)


def serve_bind_all():
    # ruleid: vygl.python.stdlib.http-server-bind-all-or-cgi
    return http.server.HTTPServer(("0.0.0.0", 8000), http.server.BaseHTTPRequestHandler)


def serve_empty_host():
    # ruleid: vygl.python.stdlib.http-server-bind-all-or-cgi
    return socketserver.TCPServer(("", 9000), socketserver.BaseRequestHandler)


def serve_wsgi(app):
    # ruleid: vygl.python.stdlib.http-server-bind-all-or-cgi
    return wsgiref.simple_server.make_server("0.0.0.0", 8080, app)


def serve_local():
    # ok: vygl.python.stdlib.http-server-bind-all-or-cgi
    return http.server.HTTPServer(("127.0.0.1", 8000), http.server.SimpleHTTPRequestHandler)
