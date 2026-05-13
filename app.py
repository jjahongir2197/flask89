from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "shop89"

products = [
    {"name": "Laptop", "price": 1000},
    {"name": "Phone", "price": 500},
    {"name": "Mouse", "price": 20}
]

@app.route("/", methods=["GET", "POST"])
def home():

    result = products

    if request.method == "POST":

        keyword = request.form["search"]
        result = [p for p in products if keyword.lower() in p["name"].lower()]

    return render_template("index.html", products=result)

@app.route("/add/<name>")
def add(name):

    if "cart" not in session:
        session["cart"] = []

    session["cart"].append(name)
    session.modified = True

    return redirect("/cart")

@app.route("/cart")
def cart():

    return render_template("cart.html", cart=session.get("cart", []))

if __name__ == "__main__":
    app.run(debug=True)
