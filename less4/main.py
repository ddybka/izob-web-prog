from http.server import BaseHTTPRequestHandler, HTTPServer

class WebServerHandler(BaseHTTPRequestHandler):
    def do_GET(self):

        if self.path.endswith("/"):
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            output = """
            <link rel="stylesheet" href="/styles.css">
            <h1>Hello World!</h1>
            """
            self.wfile.write(output.encode("utf8"))
            return
        elif self.path.endswith("/about"):
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            output = """
            <h1>Обо мне</h1>
            <p>
                Меня зовут Даня. Мне <i>7</i> лет.
            </p>
            """
            self.wfile.write(output.encode("utf8"))
            return
        elif self.path.endswith("/pancakes"):
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            output = """
            Обо мне
            """
            self.wfile.write(output.encode("utf8"))
            return
        elif self.path.endswith("/styles.css"):
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            output = """
            h1 {
                color: red;
            }

            p {
                margin-top: 100px;
                font-size: 100px;
            }
            """
            self.wfile.write(output.encode("utf8"))
            return

port = 8000
server = HTTPServer(('', port), WebServerHandler)
print("Сервер запущен на порту: " + str(port))
print("Для открытия в браузере используйте адрес: http://localhost:" + str(port))
server.serve_forever()
