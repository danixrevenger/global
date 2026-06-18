'''Global Project: WSGI + PostgreSQL'''
import psycopg2

import app.lib as lib

class Handler:
    def __init__(self, environ, start_response) -> None:
        self.ip = environ.get('REMOTE_ADDR', '')
        self.path = environ.get('PATH_INFO', '/')
        self.method = environ.get('REQUEST_METHOD', 'GET')
        self.query_string = environ.get('QUERY_STRING', '')
        self.host = environ.get('HTTP_HOST', '')
        self.user_agent = environ.get('HTTP_USER_AGENT', '')

        self.content_length = int(environ.get('CONTENT_LENGTH', 0) or 0)
        self.content_type = environ.get('CONTENT_TYPE', '')
        self.cookies = environ.get('HTTP_COOKIE', '')
        self.is_secure = environ.get('HTTPS', '') == 'on'

        self.body_stream = environ.get('wsgi.input')

        self._start_response = start_response

    def __call__(self) -> list[bytes]:
        if self.method == 'GET':
            return self.GET()
        elif self.method == 'POST':
            return self.POST()
        else:
            return lib.NotFound(self._start_response)()

    def GET(self) -> list[bytes]:
        return [b'404 Not Found']

    def POST(self) -> list[bytes]:
        return [b'404 Not Found']

    def start(self):
        status = '200 OK'
        response_headers = [('Content-Type', 'text/html; charset=utf-8')]
        self._start_response(status, response_headers)

def html_encode(html) -> list[bytes]:
    return [html.encode('utf-8')]

def render_pg_status() -> str:
    # Parámetros de conexión
    db_config = {
        "host": "localhost",
        "port": "5432",
        "database": "postgres",
        "user": "postgres",
        "password": "446512"
        }
    try:
        # Intentamos levantar el puente hacia PostgreSQL
        conn = psycopg2.connect(**db_config)
        cursor = conn.cursor()
        # Le pedimos al motor que ejecute una consulta nativa de verificación
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()[0]
        # Cerramos los flujos
        cursor.close()
        conn.close()
        # HTML si la conexión es exitosa
        html = f"""
        <html>
            <body style="font-family: Arial, sans-serif; margin: 40px; background: #f4f9f4;">
                <h1 style="color: #2e7d32;">✓ WSGI y PostgreSQL están Conectados</h1>
                <p><strong>Estado:</strong> Apache está ejecutando Python y Python lee la Base de Datos.</p>
                <p style="background: #e8f5e9; padding: 15px; border-left: 5px solid #2e7d32;">
                    <strong>Datos devueltos por PostgreSQL:</strong><br>{db_version}
                </p>
            </body>
        </html>
        """
    except Exception as e:
        # HTML si ocurre un fallo en el conector
        html = f"""
        <html>
            <body style="font-family: Arial, sans-serif; margin: 40px; background: #fff5f5;">
                <h1 style="color: #c62828;">✗ Error de enlace WSGI -> PostgreSQL</h1>
                <p>Apache y Python funcionan, pero Python NO puede entrar a la Base de Datos.</p>
                <p style="background: #ffebee; padding: 15px; border-left: 5px solid #c62828; color: #c62828;">
                    <strong>Detalle del fallo:</strong> {str(e)}
                </p>
            </body>
        </html>
        """
    return html
