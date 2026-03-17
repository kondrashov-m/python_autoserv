#Разработчик kondrashov-m (17/01/25)

import http.server
import socketserver

PORT = 80  # Укажите порт, на котором будет работать сервер

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Сервер работает на порту {PORT}")
    httpd.serve_forever()
