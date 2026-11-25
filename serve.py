"""Local preview server for the Allura Media site that disables browser caching,
so edits show up on a normal refresh.

Usage: python serve.py [port] [directory]   (defaults: 5178, allura-media)
"""
import functools
import http.server
import sys


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        super().end_headers()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5178
    directory = sys.argv[2] if len(sys.argv) > 2 else "allura-media"
    handler = functools.partial(NoCacheHandler, directory=directory)
    print(f"Serving {directory} at http://localhost:{port}")
    http.server.ThreadingHTTPServer(("", port), handler).serve_forever()
