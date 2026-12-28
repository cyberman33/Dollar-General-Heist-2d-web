#!/usr/bin/env python3
"""Serve this folder over HTTP for the Gary web (wasm) build.

Browsers block wasm / asset loading from file:// pages, so the build has to
be opened through a web server. This script serves the folder it lives in on
http://127.0.0.1:<port>/ and opens the default browser.

    python3 serve.py [--port 8080] [--no-open]

If the port is busy the next free port is used. .wasm is served as
application/wasm and caching is disabled so rebuilt files show up.
"""
import http.server
import os
import socketserver
import sys
import threading
import webbrowser


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map)
    extensions_map.update({
        ".wasm": "application/wasm",
        ".js": "text/javascript",
        ".mjs": "text/javascript",
        ".json": "application/json",
        ".ogg": "audio/ogg",
        ".mp4": "video/mp4",
    })

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # quiet


def main():
    port = 8080
    open_browser = True
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--port" and i + 1 < len(args):
            port = int(args[i + 1])
            i += 2
            continue
        if a.startswith("--port="):
            port = int(a.split("=", 1)[1])
            i += 1
            continue
        if a == "--no-open":
            open_browser = False
            i += 1
            continue
        if a in ("-h", "--help"):
            print(__doc__)
            return 0
        i += 1

    root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(root)
    httpd = None
    for p in range(port, port + 20):
        try:
            httpd = socketserver.ThreadingTCPServer(("127.0.0.1", p), Handler)
            port = p
            break
        except OSError:
            continue
    if httpd is None:
        print("error: no free port in %d..%d" % (port, port + 19))
        return 1
    httpd.daemon_threads = True
    url = "http://127.0.0.1:%d/" % port
    print("Serving %s" % root)
    print("Open:   %s" % url)
    print("Stop:   Ctrl+C")
    if open_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
