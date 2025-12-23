from flask import Flask, render_template
import requests as req
app = Flask(__name__)

products_data = {
    "WhiskasTuna": {
        "name": "Whiskas Tuna",
        "price": "Rp 25.000",
        "image": "img/WhiskasTuna.png",
        "description": "Makanan kucing kering dengan nutrisi lengkap dan rasa tuna."
    },
    "makanananjing": {
        "name": "Pedigree Beef",
        "price": "Rp 35.000",
        "image": "img/makanananjingt.jpg",
        "description": "Makanan anjing dengan rasa daging sapi berkualitas."
    },
    "ShebaWet": {
        "name": "Sheba Wet Food",
        "price": "Rp 18.000",
        "image": "img/ShebaWet.png",
        "description": "Makanan basah premium untuk kucing."
    },
    "KandangAnjing": {
        "name": "Kandang Anjing",
        "price": "Rp 100.000",
        "image": "img/kandanganjing.png",
        "description": "Tempat untuk menempatkan anjing yang nyaman dan aman."
    },
    "KandangKucing": {
        "name": "Kandang Kucing",
        "price": "Rp 100.000",
        "image": "img/kandangkucing.png",
        "description": "Tempat untuk menempatkan kucing yang nyaman dan aman."
    },
    "Alatkebersihan": {
        "name": "Alat Kebersihan",
        "price": "Rp 50.000",
        "image": "img/alatkebersihan.png",
        "description": "Peralatan untuk membersihkan kandang hewan peliharaan kalian."
    }
}


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/products")
def products():
    return render_template("products.html")

@app.route("/products/<slug>")
def products_detail(slug):
    product = products_data.get(slug)

    if not product:
        return "Produk tidak ditemukan", 404
    
    return render_template("products_detail.html", product=product)


if __name__ == "__main__":
    app.run(debug=True)
