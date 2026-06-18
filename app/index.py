'''Global Project: WSGI + PostgreSQL'''

import re

from . import req

class Index:
    url_mapping = {
        re.compile(r'^/$'): req.PGInfo,
        }

    def __init__(self, environ, start_response) -> None:
        self.handler = None
        self.environ = environ
        self.start_response = start_response
        self.path = environ.get('PATH_INFO', '/')
        self.method = environ.get('REQUEST_METHOD', 'GET')

        for pattern, handler_class in self.url_mapping.items():
            if pattern.match(self.path):
                self.handler = handler_class(environ, start_response)
                break

    def __call__(self):
        print(self.handler)
        return self.handler() if self.handler else [b'404 Not Found']
