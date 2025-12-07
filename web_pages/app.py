from flask import Flask, request, make_response

app = Flask(__name__)

def get_contacts_html():
    """Читает содержимое файла contacts.html."""
    try:
        with open("contacts.html", "r", encoding="utf-8") as f: # Явно указываем кодировку
            html_content = f.read()
        return html_content
    except FileNotFoundError:
        return "<h1>Ошибка: Файл contacts.html не найден</h1>", 404  # Возвращаем код 404 в случае ошибки
    except Exception as e:
        return f"<h1>Ошибка при чтении файла: {e}</h1>", 500 # Обрабатываем другие возможные ошибки

@app.route("/", methods=['GET', 'POST'])  # Определяем маршрут и поддерживаемые методы
def contacts():
    """Возвращает страницу contacts.html для всех GET-запросов и обрабатывает POST-запросы."""
    if request.method == 'GET':
        html_content = get_contacts_html()
        response = make_response(html_content)
        response.headers['Content-Type'] = 'text/html; charset=utf-8'  # Явно устанавливаем кодировку для HTML-ответа
        return response
    elif request.method == 'POST':
        # Обработка POST-запроса
        data = request.form  # Получаем данные из формы
        print("Получены данные POST-запроса:")
        for key, value in data.items():
            print(f"{key}: {value}")
        return "Данные успешно получены и напечатаны в консоль", 200 # Возвращаем успешный ответ

if __name__ == "__main__":
    app.run(debug=True)
