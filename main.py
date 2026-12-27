"""Entrega so a tela do controle (para hospedar no Railway).

Nao comanda nenhum PC: os botoes falam direto com o computador, pelo Wi-Fi de casa.
"""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PASTA = Path(__file__).resolve().parent
ARQUIVOS = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/manifest.webmanifest": ("manifest.webmanifest", "application/manifest+json"),
    "/sw.js": ("sw.js", "text/javascript; charset=utf-8"),
    "/icone-192.png": ("icone-192.png", "image/png"),
    "/icone-512.png": ("icone-512.png", "image/png"),
    "/icone-mask.png": ("icone-mask.png", "image/png"),
    "/apple-touch-icon.png": ("apple-touch-icon.png", "image/png"),
}


class Tela(BaseHTTPRequestHandler):
    timeout = 30

    def do_GET(self):
        nome, tipo = ARQUIVOS.get(self.path.split("?")[0], (None, "text/plain"))
        corpo = (PASTA / nome).read_bytes() if nome else b"Nao encontrado"
        self.send_response(200 if nome else 404)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(corpo)

    do_HEAD = do_GET

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT", 8080))), Tela).serve_forever()
