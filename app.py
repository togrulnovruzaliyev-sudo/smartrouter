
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
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TOYLAND — Kids Toy Store</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #fffaf4;
    color: #263238;
}

header {
    background: white;
    padding: 20px 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 3px 15px rgba(0,0,0,.06);
}

.logo {
    font-size: 28px;
    font-weight: 900;
    color: #ff7043;
}

nav a {
    margin-left: 25px;
    text-decoration: none;
    color: #444;
    font-weight: bold;
}

.hero {
    padding: 65px 7%;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 35px;
    background: #fff0dc;
}

.hero-text {
    max-width: 500px;
}

.hero h1 {
    font-size: 48px;
    margin-bottom: 20px;
    color: #293b50;
}

.hero p {
    font-size: 18px;
    line-height: 1.7;
    color: #65717d;
    margin-bottom: 25px;
}

.hero img {
    width: 48%;
    border-radius: 25px;
    object-fit: cover;
}

.btn {
    display: inline-block;
    background: #ff7043;
    color: white;
    padding: 15px 27px;
    border-radius: 30px;
    text-decoration: none;
    font-weight: bold;
}

.section {
    padding: 60px 7%;
}

.section h2 {
    text-align: center;
    font-size: 34px;
    margin-bottom: 35px;
}

.products {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 25px;
}

.product {
    background: white;
    border-radius: 20px;
    overflow: hidden;
    box-shadow: 0 5px 20px rgba(0,0,0,.07);
    text-align: center;
    padding-bottom: 25px;
    transition: .3s;
}

.product:hover {
    transform: translateY(-6px);
}

.product img {
    width: 100%;
    height: 220px;
    object-fit: cover;
}

.product h3 {
    margin: 18px 10px 8px;
    font-size: 20px;
}

.price {
    color: #ff7043;
    font-size: 22px;
    font-weight: bold;
    margin: 12px;
}

.product button {
    border: none;
    background: #ff7043;
    color: white;
    padding: 12px 25px;
    border-radius: 25px;
    cursor: pointer;
    font-weight: bold;
}

.benefits {
    background: #e9f7f1;
    padding: 45px 7%;
    text-align: center;
}

.benefits h2 {
    margin-bottom: 25px;
}

.benefit-list {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 35px;
    font-size: 17px;
}

footer {
    background: #293b50;
    color: white;
    text-align: center;
    padding: 35px 20px;
}

footer p {
    margin-top: 10px;
    color: #d5dce3;
}

@media(max-width: 700px) {
    header {
        flex-direction: column;
        gap: 15px;
    }

    nav a {
        margin: 0 8px;
        font-size: 13px;
    }

    .hero {
        flex-direction: column;
        text-align: center;
    }

    .hero h1 {
        font-size: 34px;
    }

    .hero img {
        width: 100%;
    }
}
</style>
</head>

<body>

<header>
    <div class="logo">🧸 TOYLAND</div>
    <nav>
        <a href="#home">Home</a>
        <a href="#products">Toys</a>
        <a href="#contact">Contact</a>
    </nav>
</header>

<section class="hero" id="home">
    <div class="hero-text">
        <h1>Big Smiles Start With Little Toys!</h1>
        <p>
            Discover a magical world of fun, creativity
            and imagination. Find the perfect toy for
            every little dreamer!
        </p>
        <a href="#products" class="btn">Explore Toys</a>
    </div>

    <img src="https://images.unsplash.com/photo-1558060370-d644479cb6f7?w=1000"
         alt="Colorful children's toys">
</section>

<section class="section" id="products">
    <h2>Our Bestselling Toys 🎁</h2>

    <div class="products">

        <div class="product">
            <img src="https://images.unsplash.com/photo-1563901935883-cb4d6f4a4b3b?w=600"
                 alt="Teddy bear">
            <h3>Soft Teddy Bear</h3>
            <p>Perfect cuddling friend</p>
            <div class="price">$19.99</div>
            <button onclick="buy('Soft Teddy Bear')">Buy Now</button>
        </div>

        <div class="product">
            <img src="https://images.unsplash.com/photo-1599623560574-39d485900c95?w=600"
                 alt="Building blocks">
            <h3>Creative Building Blocks</h3>
            <p>Learn while playing</p>
            <div class="price">$24.99</div>
            <button onclick="buy('Creative Building Blocks')">Buy Now</button>
        </div>

        <div class="product">
            <img src="https://images.unsplash.com/photo-1594787318286-3d835c1d207f?w=600"
                 alt="Toy car">
            <h3>Racing Toy Car</h3>
            <p>Adventure starts here</p>
            <div class="price">$14.99</div>
            <button onclick="buy('Racing Toy Car')">Buy Now</button>
        </div>

        <div class="product">
            <img src="https://images.unsplash.com/photo-1515488042361-ee00e0ddd4e4?w=600"
                 alt="Colorful toys">
            <h3>Creative Toy Set</h3>
            <p>Fun for little explorers</p>
            <div class="price">$29.99</div>
            <button onclick="buy('Creative Toy Set')">Buy Now</button>
        </div>

    </div>
</section>

<section class="benefits">
    <h2>Why Parents Love TOYLAND ❤️</h2>
    <div class="benefit-list">
        <div>🚚 Fast Delivery</div>
        <div>🧸 Quality Toys</div>
        <div>🔒 Secure Shopping</div>
        <div>🎁 Wonderful Gifts</div>
    </div>
</section>

<footer id="contact">
    <h2>TOYLAND 🧸</h2>
    <p>Making Childhood More Magical!</p>
    <p>Contact: your-email@example.com</p>
    <p>© 2026 TOYLAND. All rights reserved.</p>
</footer>

<script>
function buy(product) {
    alert("Thank you for your interest in " + product +
          "! Please contact our store to place your order.");
}
</script>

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
