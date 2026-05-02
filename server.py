import http.server
import socketserver
import webbrowser
import threading
import time
import os
import sys

FILE = "evangelion-v4_1.html"
PORT = 3213

os.chdir(os.path.dirname(os.path.abspath(__file__)))

if not os.path.exists(FILE):
    print(f"ERROR: {FILE} not found in {os.getcwd()}")
    input("Press Enter to exit...")
    sys.exit(1)

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def open_browser():
    time.sleep(1.5)
    webbrowser.open(f"http://localhost:{PORT}/{FILE}")

print(f"\n  EVA Server running: http://localhost:{PORT}/{FILE}")
print(f"  Stop: Ctrl+C\n")

threading.Thread(target=open_browser, daemon=True).start()

with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server stopped.")
