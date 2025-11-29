from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Открываем файл "contacts.html" и читаем содержимое
        with open('contacts.html', 'r', encoding='utf-8') as f:
            page_content = f.read()

        # Отправляем ответ с кодом 200
        self.send_response(200)
        # Указываем заголовок типа содержимого
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()

        # Отправляем содержимое страницы
        self.wfile.write(page_content.encode('utf-8'))

# Задаем адрес и порт сервера
server_address = ('', 8000)
httpd = HTTPServer(server_address, MyHandler)

print("Запуск сервера на http://localhost:8000")
httpd.serve_forever()


# Запускаем main, только если скрипт запускается напрямую
if __name__ == "__main__":
    main()
