from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

class WebServerHandler(BaseHTTPRequestHandler):
    def do_GET(self):

        if self.path == "/":
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()

            output = """
            <h1>Анкета</h1>

            <form action="/result" method="GET">
                <p>Имя:</p>
                <input type="text" name="name">

                <p>Возраст:</p>
                <input type="text" name="age">

                <p>Город:</p>
                <input type="text" name="city">

                <br><br>
                <button type="submit">Отправить</button>
            </form>
            """

            self.wfile.write(output.encode("utf8"))
            return

        elif self.path.startswith("/result"):
            # Получаем данные из адресной строки
            query = urlparse(self.path).query
            params = parse_qs(query)

            # Читаем значения полей
            name = params.get("name", [""])[0]
            age = params.get("age", [""])[0]
            city = params.get("city", [""])[0]

            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()

            output = f"""
            <h1>Результат</h1>

            <p>Имя: {name}</p>
            <p>Возраст: {age}</p>
            <p>Город: {city}</p>

            <a href="/">Назад</a>
            """

            self.wfile.write(output.encode("utf8"))
            return


port = 8000
server = HTTPServer(('', port), WebServerHandler)

print("Сервер запущен на порту: " + str(port))
print("Для открытия в браузере используйте адрес: http://localhost:" + str(port))

server.serve_forever()

#
#
#
#
