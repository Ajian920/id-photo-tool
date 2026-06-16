import http.server
import socketserver
import os
import webbrowser
import sys
import signal

PORT = 8080
DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

def signal_handler(sig, frame):
    print("\n服务器已停止")
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    url = f"http://localhost:{PORT}/index.html"
    print("=" * 50)
    print(f"  证件照工作室 Pro 已启动")
    print(f"  访问地址: {url}")
    print(f"  按 Ctrl+C 停止服务器")
    print("=" * 50)
    webbrowser.open(url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n服务器已停止")
