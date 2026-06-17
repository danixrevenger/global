import sys
# Asegura que Apache encuentre los archivos de tu app
sys.path.insert(0, 'C:/xampp/htdocs/mi_proyecto_python')

def application(_environ, start_response):
    status = '200 OK'
    output = b"Hola Mundo desde Python corriendo en Apache XAMPP!"

    response_headers = [
        ('Content-type', 'text/plain'),
        ('Content-Length', str(len(output))),
        ]
    start_response(status, response_headers)

    return [output]
