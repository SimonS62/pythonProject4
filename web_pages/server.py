import http.server
import socketserver

PORT = 8000

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = 'index.html'
        elif self.path == '/catalog':
            self.path = 'catalog.html'
        elif self.path == '/category':
            self.path = 'category.html'
        else:
            self.path = 'contacts.html' # Все остальные запросы ведут на contacts.html
        try:
            with open(self.path, 'r', encoding='utf-8') as f:
                html_content = f.read()

            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))

        except FileNotFoundError:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write(b"File not found")


with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
    print("Запущен сервер на порту", PORT)
    httpd.serve_forever()
