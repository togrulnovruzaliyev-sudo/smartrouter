
from flask import Flask, request, redirect
import requests
import ipaddress

app = Flask(__name__)

DESTINATION_URL = "https://tgjpxb.com/LKdU"


def get_country():
    ip = request.headers.get("CF-Connecting-IP", "").strip()

    if not ip:
        return None

    try:
        address = ipaddress.ip_address(ip)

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

        return None

    except Exception as e:
        print("GEOIP ERROR:", e)
        return None


@app.route("/")
def home():
    country = get_country()

    # Uzbekistan
    if country == "UZ":
        return """
        <!DOCTYPE html>
        <html lang="uz">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Maxsus bonuslar</title>
            <style>
                body {
                    margin: 0;
                    min-height: 100vh;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    padding: 20px;
                    font-family: Arial, sans-serif;
                    background: linear-gradient(135deg, #092c24, #14634a);
                    color: white;
                    text-align: center;
                }
                .card {
                    max-width: 500px;
                    padding: 40px 25px;
                    background: rgba(255,255,255,.10);
                    border-radius: 24px;
                }
                h1 { font-size: 32px; }
                p { font-size: 18px; line-height: 1.6; }
                a {
                    display: inline-block;
                    margin-top: 20px;
                    padding: 17px 30px;
                    background: #e7c56a;
                    color: #17251d;
                    text-decoration: none;
                    font-weight: bold;
                    border-radius: 12px;
                }
            </style>
        </head>
        <body>
            <div class="card">
                <h1>Ajoyib yangilik!</h1>
                <h2>Siz uchun maxsus bonuslar!</h2>
                <p>
                    Endi biz bilan yanada ko‘proq o‘ynang!
                    Siz uchun bonuslar mavjud.
                    Tugmani bosing va bonuslar haqida
                    batafsil ma’lumot oling!
                </p>
                <a href="/continue">BONUSLARNI OLISH</a>
                <p style="font-size:13px">
                    Bonus shartlari va foydalanish qoidalari bilan tanishing.
                </p>
            </div>
        </body>
        </html>
        """

    # Country could not be determined
    if country is None:
        return """
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Региональная доступность</title>
        </head>
        <body style="font-family:Arial;text-align:center;padding:60px 20px">
            <h1>Не удалось определить ваш регион</h1>
            <p>Пожалуйста, попробуйте открыть страницу позже.</p>
        </body>
        </html>
        """

    # Other regions
    return """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Скоро открытие</title>

        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                min-height: 100vh;
                padding: 25px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #e8edf2, #f8f5ef);
                color: #293747;
            }

            .card {
                width: 100%;
                max-width: 560px;
                background: white;
                border-radius: 24px;
                overflow: hidden;
                text-align: center;
                box-shadow: 0 15px 45px rgba(0,0,0,.10);
            }

            .photo {
                width: 100%;
                height: 250px;
                object-fit: cover;
                display: block;
            }

            .content {
                padding: 35px 28px 40px;
            }

            .icon {
                font-size: 45px;
                margin-bottom: 15px;
            }

            h1 {
                font-size: 27px;
                line-height: 1.3;
                margin: 0 0 18px;
            }

            p {
                font-size: 17px;
                line-height: 1.7;
                color: #687583;
            }

            .coming {
                margin-top: 25px;
                padding: 17px;
                border-radius: 14px;
                background: #edf3f7;
                color: #294a62;
                font-weight: bold;
            }

            .footer {
                font-size: 13px;
                color: #9aa3ab;
                margin-top: 25px;
            }

            @media(max-width: 480px) {
                .photo { height: 190px; }
                .content { padding: 28px 20px; }
                h1 { font-size: 23px; }
            }
        </style>
    </head>

    <body>
        <div class="card">

            <img class="photo"
                 src="https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?w=1200"
                 alt="Beautiful peaceful landscape">

            <div class="content">
                <div class="icon">🌍</div>

                <h1>Сервис недоступен для вашего региона</h1>

                <p>
                    Приносим свои искренние извинения
                    за доставленные неудобства.
                </p>

                <div class="coming">
                    ✨ Скоро сервис будет доступен в вашем регионе!
                </div>

                <p class="footer">
                    Благодарим вас за интерес и терпение ❤️
                </p>
            </div>
        </div>
    </body>
    </html>
    """


@app.route("/continue")
def continue_page():
    country = get_country()

    if country == "UZ":
        return redirect(DESTINATION_URL)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
