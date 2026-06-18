import sys
import os

ruta_proyecto = 'D:/Biblioteca/Coding/Global'
if ruta_proyecto not in sys.path:
    sys.path.insert(0, ruta_proyecto)

import app
from main import html_encode, render_pg_status

def application(environ, start_response):
    return app.Index(environ, start_response)()
