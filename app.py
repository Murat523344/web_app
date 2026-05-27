#!/usr/bin/env python3
"""Простое веб-приложение с обработкой GET и POST запросов."""

from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse


class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    """Обработчик HTTP запросов."""

    def do_GET(self):
        """Обработка GET запросов."""
        if self.path == '/' or self.path == '/index.html':
            self.serve_html('templates/index.html')
        elif self.path == '/contacts':
            self.serve_html('templates/contacts.html')
        elif self.path == '/about':
            self.serve_html('templates/about.html')
        else:
            self.send_error_page(404, 'Not Found', 'templates/404.html')

    def do_POST(self):
        """Обработка POST запросов."""
        if self.path == '/submit-form':
            # Получаем длину содержимого
            content_length = int(self.headers.get('Content-Length', 0))
            
            # Читаем данные POST запроса
            post_data = self.rfile.read(content_length)
            
            # Декодируем данные
            data_string = post_data.decode('utf-8')
            
            # Парсим данные формы
            parsed_data = urllib.parse.parse_qs(data_string)
            
            # Преобразуем значения из списков в строки
            form_data = {key: value[0] for key, value in parsed_data.items()}
            
            # Выводим данные в консоль
            print("\n" + "=" * 60)
            print("📧 ПОЛУЧЕНО НОВОЕ СООБЩЕНИЕ")
            print("=" * 60)
            print(f"📝 Имя: {form_data.get('name', 'Не указано')}")
            print(f"📧 Email: {form_data.get('email', 'Не указано')}")
            print(f"📞 Телефон: {form_data.get('phone', 'Не указано')}")
            print(f"💬 Сообщение: {form_data.get('message', 'Не указано')}")
            print("=" * 60)
            print("✅ Данные сохранены в консоль\n")
            
            # Отправляем страницу с подтверждением
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            confirmation_html = """
            <!DOCTYPE html>
            <html lang="ru">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Сообщение отправлено</title>
                <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/css/bootstrap.min.css" rel="stylesheet">
            </head>
            <body class="bg-light">
                <div class="container text-center py-5">
                    <div class="py-5">
                        <h1 class="display-4 text-success mb-4">✓</h1>
                        <h2 class="mb-4">Сообщение отправлено!</h2>
                        <p class="lead mb-4">Спасибо за обращение. Мы свяжемся с вами в ближайшее время.</p>
                        <a href="/contacts" class="btn btn-primary">Вернуться к контактам</a>
                    </div>
                </div>
            </body>
            </html>
            """
            self.wfile.write(confirmation_html.encode('utf-8'))
        else:
            self.send_error_page(404, 'Not Found', 'templates/404.html')

    def serve_html(self, filepath):
        """Отправка HTML файла."""
        try:
            # Используем контекстный менеджер для чтения файла
            with open(filepath, 'r', encoding='utf-8') as file:
                content = file.read()
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error_page(500, 'Internal Server Error', 'templates/500.html')

    def send_error_page(self, status_code, status_message, error_template):
        """Отправка страницы с ошибкой."""
        try:
            with open(error_template, 'r', encoding='utf-8') as file:
                content = file.read()
            
            self.send_response(status_code)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            # Если шаблон ошибки не найден, отправляем простой текст
            self.send_response(status_code)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(f"<h1>{status_code} {status_message}</h1>".encode('utf-8'))

    def log_message(self, format, *args):
        """Переопределяем метод логирования для вывода в консоль."""
        print(f"[{self.address_string()}] {format % args}")


def run_server(port=8080):
    """Запуск веб-сервера."""
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    
    print("\n" + "=" * 60)
    print("🚀 ВЕБ-СЕРВЕР ЗАПУЩЕН")
    print("=" * 60)
    print(f"📍 Адрес: http://localhost:{port}")
    print(f"📄 Страница контактов: http://localhost:{port}/contacts")
    print("=" * 60)
    print("Для остановки сервера нажмите Ctrl+C\n")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n" + "=" * 60)
        print("🛑 ВЕБ-СЕРВЕР ОСТАНОВЛЕН")
        print("=" * 60)
        httpd.server_close()


if __name__ == '__main__':
    run_server()
