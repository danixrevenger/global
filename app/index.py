'''Global Project: WSGI + PostgreSQL'''

import re

from . import req

from .lib import http

class Index:
    url_mapping = {
        re.compile(r'^/$'): req.PGInfo,
        }

    def __init__(self, environ, start_response) -> None:
        path = environ.get('PATH_INFO', '/')
        self._start_response = start_response
        for pattern, handler_class in self.url_mapping.items():
            if pattern.match(path):
                self.handler = handler_class(environ, start_response)
                break
        else:
            self.handler = None

    def __call__(self):
        return (
            self.handler()
            if self.handler
            else http.NotFound(self._start_response)()
            )
