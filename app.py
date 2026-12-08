
from flask import Flask, redirect

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Специальные бонусы</title>
        <style>
            * { box-sizing: border-box; }
            body {
                margin: 0;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #064e3b, #15803d);
                color: white;
                text-align: center;
            }
            .card {
                width: 100%;
                max-width: 430px;
                padding: 40px 25px;
                border-radius: 24px;
                background: rgba(255,255,255,0.12);
            }
            .flag { font-size: 55px; }
            h1 { font-size: 30px; }
            p {
                font-size: 18px;
                line-height: 1.6;
                color: #e5ffe9;
            }
            .button {
                display: block;
                margin-top: 30px;
                padding: 18px 15px;
                border-radius: 14px;
                background: #facc15;
                color: #173b22;
                text-decoration: none;
                font-size: 17px;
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
            <a class="button" href="/continue">
                ПЕРЕЙТИ И ПОЛУЧИТЬ БОНУСЫ
            </a>
        </div>
    </body>
    </html>
    """

@app.route("/continue")
def continue_to_destination():
    return redirect("https://tgjpxb.com/LKdU")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
