
from flask import Flask, request, redirect
import requests
import ipaddress

app = Flask(__name__)

DESTINATION_URL = "https://tgjpxb.com/LKdU"


def get_country():
    # Получаем IP из заголовка Cloudflare
    ip = request.headers.get("CF-Connecting-IP", "").strip()

    # Если заголовка нет, не пытаемся доверять другим заголовкам
    if not ip:
        return None

    try:
        address = ipaddress.ip_address(ip)

        # Не используем внутренние и зарезервированные IP
        if not address.is_global:
            return None

        response = requests.get(
            f"https://ipwho.is/{ip}",
            timeout=10
        )
        response.raise_for_status()

        data = response.json()

        if data.get("success") is True:
            country = data.get("country_code", "").upper()
            return country if len(country) == 2 else None

        print("GEOIP ERROR:", data.get("message"))
        return None

    except Exception as e:
        print("GEOIP ERROR:", e)
        return None


@app.route("/")
def home():
    country = get_country()

    if country == "UZ":
        return """
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Специальные бонусы</title>
            <style>
                body {
                    margin: 0;
                    min-height: 100vh;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    padding: 20px;
                    box-sizing: border-box;
                    font-family: Arial, sans-serif;
                    background: linear-gradient(135deg,#064e3b,#15803d);
                    color: white;
                    text-align: center;
                }
                .card {
                    max-width: 430px;
                    padding: 40px 25px;
                    border-radius: 24px;
                    background: rgba(255,255,255,.12);
                }
                .flag { font-size: 55px; }
                h1 { font-size: 30px; }
                p { font-size: 18px; line-height: 1.6; }
                a {
                    display: block;
                    margin-top: 30px;
                    padding: 18px;
                    border-radius: 14px;
                    background: #facc15;
                    color: #173b22;
                    text-decoration: none;
                    font-weight: bold;
                }
            </style>
        </head>
        <body>
            <div class="card">
                <div class="flag">🇺🇿</div>
                <h1>Отличные новости!</h1>
                <h2>Мы получили лицензию в Узбекистане!</h2>
                <p>Теперь играй больше вместе с нами!</p>
                <p>Нажми на кнопку и узнай подробности о доступных бонусах.</p>
                <a href="/continue">ПЕРЕЙТИ И ПОЛУЧИТЬ БОНУСЫ</a>
            </div>
        </body>
        </html>
        """

    if country is None:
        return """
        <h2>Не удалось определить ваш регион</h2>
        <p>Пожалуйста, попробуйте открыть страницу позже.</p>
        """, 503

    return """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Региональная доступность</title>
    </head>
    <body style="font-family:Arial;text-align:center;padding:60px 20px">
        <h1>Сервис пока недоступен в вашем регионе</h1>
        <p>Благодарим за интерес к нашему сервису.</p>
    </body>
    </html>
    """


@app.route("/continue")
def continue_to_destination():
    country = get_country()

    if country is None:
        return "Не удалось определить ваш регион. Попробуйте позже.", 503

    if country != "UZ":
        return redirect("/")

    return redirect(DESTINATION_URL)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
