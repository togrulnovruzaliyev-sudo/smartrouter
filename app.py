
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
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LUXORA | Premium Furniture</title>
<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Arial, sans-serif;
    color: #28251f;
    background: #f7f5f0;
}

header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 25px 7%;
    background: #171713;
    color: white;
}

.logo {
    font-family: Georgia, serif;
    font-size: 30px;
    letter-spacing: 5px;
    color: #d5b77a;
}

nav a {
    color: white;
    text-decoration: none;
    margin-left: 25px;
    font-size: 13px;
    letter-spacing: 1px;
}

.hero {
    min-height: 580px;
    background:
      linear-gradient(90deg,rgba(0,0,0,.65),rgba(0,0,0,.05)),
      url("https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=1800");
    background-size: cover;
    background-position: center;
    display: flex;
    align-items: center;
    padding: 8%;
    color: white;
}

.hero-content { max-width: 540px; }

.hero h1 {
    font-family: Georgia, serif;
    font-size: clamp(42px,6vw,72px);
    font-weight: normal;
    margin-bottom: 20px;
}

.hero p {
    font-size: 17px;
    line-height: 1.8;
}

.button {
    display: inline-block;
    margin-top: 25px;
    padding: 17px 32px;
    background: #c5a46d;
    color: #171713;
    text-decoration: none;
    font-weight: bold;
    letter-spacing: 1px;
}

.section {
    padding: 75px 7%;
    text-align: center;
}

.section h2 {
    font-family: Georgia, serif;
    font-size: 38px;
    font-weight: normal;
}

.subtitle {
    color: #777;
    margin-bottom: 45px;
}

.products {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(240px,1fr));
    gap: 28px;
    text-align: left;
}

.product {
    background: white;
    padding-bottom: 22px;
}

.product img {
    width: 100%;
    height: 290px;
    object-fit: cover;
}

.product h3 {
    margin: 18px 18px 8px;
    font-family: Georgia, serif;
    font-size: 22px;
}

.product p {
    margin: 0 18px;
    color: #a18453;
}

.about {
    background: #eae5dc;
    padding: 75px 10%;
    text-align: center;
}

.about p {
    max-width: 750px;
    margin: auto;
    line-height: 1.9;
    color: #625e56;
}

footer {
    background: #171713;
    color: #ccc;
    text-align: center;
    padding: 35px;
}

@media(max-width:600px) {
    header { padding: 20px; }
    nav a { margin-left: 10px; font-size: 10px; }
    .logo { font-size: 23px; }
    .hero { min-height: 480px; }
}
</style>
</head>

<body>

<header>
    <div class="logo">LUXORA</div>
    <nav>
        <a href="#collection">COLLECTION</a>
        <a href="#about">ABOUT</a>
        <a href="#contact">CONTACT</a>
    </nav>
</header>

<section class="hero">
    <div class="hero-content">
        <h1>Luxury Living Starts Here</h1>
        <p>
            Discover an exclusive collection of premium furniture
            designed to transform your home into a timeless masterpiece.
        </p>
        <a class="button" href="#collection">EXPLORE COLLECTION</a>
    </div>
</section>

<section class="section" id="collection">
    <h2>Our Exclusive Collection</h2>
    <p class="subtitle">Elegance, comfort and exceptional craftsmanship.</p>

    <div class="products">

        <div class="product">
            <img src="https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=900" alt="Luxury sofa">
            <h3>Royal Comfort Sofa</h3>
            <p>From $2,490</p>
        </div>

        <div class="product">
            <img src="https://images.unsplash.com/photo-1499933374294-4584851497cc?w=900" alt="Designer table">
            <h3>Imperial Dining Table</h3>
            <p>From $3,200</p>
        </div>

        <div class="product">
            <img src="https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=900" alt="Luxury bedroom">
            <h3>Signature Bedroom</h3>
            <p>From $4,800</p>
        </div>

        <div class="product">
            <img src="https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=900" alt="Designer chair">
            <h3>Elite Designer Chair</h3>
            <p>From $890</p>
        </div>

    </div>
</section>

<section class="about" id="about">
    <h2>Designed for Extraordinary Living</h2>
    <p>
        At LUXORA, we believe furniture is more than decoration.
        It is an expression of personality, lifestyle and refined taste.
        Our collection brings together sophisticated design,
        premium materials and timeless elegance.
    </p>
</section>

<footer id="contact">
    <h2 style="font-family:Georgia;color:#d5b77a">LUXORA</h2>
    <p>Premium Furniture Collection</p>
    <p>Contact: info@luxora.example</p>
    <p>© 2026 LUXORA. All rights reserved.</p>
</footer>

</body>
</html>
