import http.server
import socketserver
import os
import json
import sys
import time
import signal
import subprocess
import urllib.request
import webbrowser

# BASE_DIR: carpeta con los archivos de la web (pioneros.html, R6.ico).
# DATA_DIR: carpeta donde se guarda datos.txt.
if getattr(sys, "frozen", False):
    # Ejecutable (.exe): los archivos de la web se descomprimen en una carpeta temporal
    # (sys._MEIPASS), pero los datos se guardan JUNTO AL .EXE para que no se borren.
    BASE_DIR = getattr(sys, "_MEIPASS", os.path.dirname(sys.executable))
    DATA_DIR = os.path.dirname(sys.executable)
    try:
        _prueba = os.path.join(DATA_DIR, ".escritura_test")
        with open(_prueba, "w") as _f:
            _f.write("ok")
        os.remove(_prueba)
    except OSError:
        # Si no se puede escribir junto al .exe, se usa una carpeta del usuario
        DATA_DIR = os.path.join(os.environ.get("APPDATA") or os.path.expanduser("~"), "R6PionerosTracker")
        os.makedirs(DATA_DIR, exist_ok=True)
else:
    # Como script .py: todo en la misma carpeta que este archivo
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = BASE_DIR
os.chdir(BASE_DIR)

PORT = 8000
DB_FILE = os.path.join(DATA_DIR, "datos.txt")

class TrackerHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Que el navegador no guarde copias: siempre pide la página y los datos al servidor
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

def es_servidor_del_tracker(port):
    """True si lo que responde en el puerto es una copia de este tracker."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/datos", timeout=2) as r:
            return isinstance(json.loads(r.read().decode("utf-8")), dict)
    except Exception:
        return False


def pids_en_puerto(port):
    """PIDs que están escuchando en el puerto (sin incluir este proceso)."""
    pids = set()
    try:
        if os.name == "nt":
            out = subprocess.run(["netstat", "-ano", "-p", "TCP"], capture_output=True,
                                 text=True, creationflags=0x08000000).stdout
            for line in out.splitlines():
                parts = line.split()
                # Un socket en escucha tiene como dirección remota "0.0.0.0:0" o "[::]:0".
                # No se usa la palabra LISTENING/ESCUCHANDO porque depende del idioma de Windows.
                if (len(parts) >= 5 and parts[1].endswith(f":{port}")
                        and parts[2].endswith(":0") and parts[-1].isdigit()):
                    pids.add(int(parts[-1]))
        else:
            out = subprocess.run(["lsof", "-t", f"-iTCP:{port}", "-sTCP:LISTEN"],
                                 capture_output=True, text=True).stdout
            pids.update(int(x) for x in out.split())
    except Exception:
        pass
    pids.discard(os.getpid())
    pids.discard(0)
    return pids


def cerrar_pid(pid):
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True,
                           creationflags=0x08000000)
        else:
            os.kill(pid, signal.SIGKILL)
    except Exception:
        pass


def crear_servidor():
    try:
        return socketserver.TCPServer(("", PORT), TrackerHandler)
    except OSError:
        pass

    # Puerto ocupado: si es otra copia del tracker, la cerramos y ocupamos su lugar
    if es_servidor_del_tracker(PORT):
        print(f"Hay otra copia abierta en el puerto {PORT}. Cerrándola...")
        for _ in range(5):
            pids = pids_en_puerto(PORT)
            print(f"Procesos en el puerto {PORT}: {sorted(pids) or 'ninguno encontrado'}")
            for pid in pids:
                cerrar_pid(pid)
            time.sleep(1)
            try:
                return socketserver.TCPServer(("", PORT), TrackerHandler)
            except OSError:
                continue

    print(f"ERROR: el puerto {PORT} está ocupado y no se ha podido liberar.")
    print("Ciérralo a mano (Administrador de tareas) y vuelve a ejecutar esto.")
    try:
        input("Pulsa Enter para salir...")
    except Exception:
        pass
    sys.exit(1)


if __name__ == "__main__":
    # En Windows, allow_reuse_address permite que DOS servidores usen el mismo puerto
    # sin avisar (y el navegador acaba hablando con el antiguo). Se desactiva ahí.
    socketserver.TCPServer.allow_reuse_address = (os.name != "nt")
    httpd = crear_servidor()

    with httpd:
        url = f"http://localhost:{PORT}"
        print(f"Servidor activo en {url}")
        print(f"Carpeta de trabajo: {BASE_DIR}")
        print(f"Datos guardados en: {DB_FILE}")
        webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor detenido.")