import http.server
import socketserver
import os
import json
import webbrowser

# Fuerza a Python a trabajar siempre dentro de la misma carpeta donde está este archivo .py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)

PORT = 8000
DB_FILE = "datos.txt"

class TrackerHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Evita que el navegador use una versión antigua guardada en caché
        self.send_header('Cache-Control', 'no-store, max-age=0')
        super().end_headers()

    def do_GET(self):
        if self.path == '/api/datos':
            self.send_response(200)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.end_headers()
            
            if os.path.exists(DB_FILE):
                with open(DB_FILE, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    self.wfile.write((content if content else "{}").encode('utf-8'))
            else:
                self.wfile.write(b"{}")
        else:
            if self.path == '/':
                self.path = '/pioneros.html'
            return super().do_GET()

    def do_POST(self):
        if self.path == '/api/datos':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            
            parsed = json.loads(post_data)
            with open(DB_FILE, 'w', encoding='utf-8') as f:
                json.dump(parsed, f, indent=4, ensure_ascii=False)
                
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(b'{"status": "ok"}')

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), TrackerHandler) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"Servidor activo en {url}")
        print(f"Carpeta de trabajo: {BASE_DIR}")
        webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor detenido.")
