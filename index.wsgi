import sys
import psycopg2

# Indica a Python dónde está tu proyecto
sys.path.insert(0, 'D:/Biblioteca/Coding/Global')

def application(environ, start_response):
    status = '200 OK'
    
    # Parámetros de conexión
    db_config = {
        "host": "localhost",
        "port": "5432",
        "database": "postgres", # Base inicial del sistema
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

    output = html.encode('utf-8')
    
    response_headers = [
        ('Content-Type', 'text/html; charset=utf-8'),
        ('Content-Length', str(len(output)))
    ]
    start_response(status, response_headers)
    return [output]
