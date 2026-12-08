
from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h2>SmartRouter работает</h2>
    <p>Проверка IP-адреса временно включена.</p>
    <a href="/debug-region">Проверить IP</a>
    """


@app.route("/debug-region")
def debug_region():
    return f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Проверка IP</title>
    </head>
    <body style="font-family:Arial;padding:30px">
        <h2>Диагностика IP</h2>
        <p><b>Remote IP:</b> {request.remote_addr}</p>
        <p><b>X-Forwarded-For:</b> {request.headers.get('X-Forwarded-For')}</p>
        <p><b>X-Real-IP:</b> {request.headers.get('X-Real-IP')}</p>
        <p><b>CF-Connecting-IP:</b> {request.headers.get('CF-Connecting-IP')}</p>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
