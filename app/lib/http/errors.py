class NotFound:
    def __init__(self, start_response) -> None:
        self._start_response = start_response

    def __call__(self) -> list[bytes]:
        status = '404 Not Found'
        response_headers = [('Content-Type', 'text/html; charset=utf-8')]
        self._start_response(status, response_headers)

        html = status
        return [html.encode('utf-8')]
