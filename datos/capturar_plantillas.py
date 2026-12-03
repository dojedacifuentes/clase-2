# -*- coding: utf-8 -*-
"""Capturas de las plantillas guiadas para las láminas «Actividad n» (img/act-m2-1.jpg …).

Uso (desde clase-2):  python datos/capturar_plantillas.py
Abre cada plantillas/entrega-mX-Y.html en un navegador sin ventana (servidor local propio) y guarda la vista del
primer paso, a 1280 × 800, en JPG.
"""
import http.server
import socketserver
import threading
from functools import partial
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
PUERTO = 3191


def main():
    h = partial(http.server.SimpleHTTPRequestHandler, directory=str(RAIZ))
    h.func.log_message = lambda *a: None
    srv = socketserver.TCPServer(('127.0.0.1', PUERTO), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={'width': 1280, 'height': 800}, device_scale_factor=1)
            for m in (2, 3):
                for t in range(1, 5):
                    pg.goto(f'http://127.0.0.1:{PUERTO}/plantillas/entrega-m{m}-{t}.html', wait_until='networkidle')
                    pg.wait_for_timeout(700)
                    # el ejemplo cargado y el paso 1 (el prompt listo para copiar)
                    for sel in ['button:has-text("Cargar ejemplo para editar")', 'button:has-text("Siguiente")']:
                        el = pg.query_selector(sel)
                        if el and el.is_visible():
                            el.click()
                            pg.wait_for_timeout(600)
                    pg.evaluate('window.scrollTo(0,0)')
                    pg.wait_for_timeout(400)
                    out = RAIZ / 'img' / f'act-m{m}-{t}.jpg'
                    pg.screenshot(path=str(out), type='jpeg', quality=78)
                    print(out.name)
            b.close()
    finally:
        srv.shutdown()


if __name__ == '__main__':
    main()
