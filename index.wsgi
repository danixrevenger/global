import sys
import os

ruta_proyecto = 'D:/Biblioteca/Coding/Global'
if ruta_proyecto not in sys.path:
    sys.path.insert(0, ruta_proyecto)

from main import html_encode, render_pg_status

def application(environ, start_response):
    status = '200 OK'
    
    html = render_pg_status()

    response_headers = [('Content-Type', 'text/html; charset=utf-8')]
    start_response(status, response_headers)
    return html_encode(html)