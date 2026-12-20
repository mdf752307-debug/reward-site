import http.server
import socketserver
import os

PORT = 8081

class SPAHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        clean_path = self.path.split('?')[0].rstrip('/')
        if clean_path == '/login' and os.path.exists('login.html'):
            self.path = '/login.html'
        return super().do_GET()

if __name__ == '__main__':
    socketserver.TCPServer.allow_reuse_address = True
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(('0.0.0.0', PORT), SPAHandler) as httpd:
        print(f'Serving on http://0.0.0.0:{PORT} (supports /login)')
        httpd.serve_forever()
