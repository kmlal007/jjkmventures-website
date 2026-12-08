"""Local preview server with caching disabled. Usage: python _build/serve.py . [port]"""
import http.server, functools, sys
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, must-revalidate')
        super().end_headers()
http.server.ThreadingHTTPServer(('127.0.0.1', int(sys.argv[2]) if len(sys.argv) > 2 else 8766), functools.partial(H, directory=sys.argv[1])).serve_forever()
