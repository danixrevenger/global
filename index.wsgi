import sys
import os

path = 'D:/Biblioteca/Coding/Global'
if path not in sys.path:
    sys.path.insert(0, path)

import app

def application(environ, start_response):
    return app.Index(environ, start_response)()
