from flask import Flask, render_template

app = Flask(__name__)
@app.route("/produtos")
def produtos():
    catalogo = [
        {"nome": "Teclado Mecânico", "preco": 250.00, "disponível": True},
        {"nome": "Mouse Gamer", "preco": 120.50, "disponível": True},
        {"nome": "Monitor 24\"", "preco": 890.00, "disponível": True},
        {"nome": "Headset USB", "preco": 180.00, "disponível": False}
    ]
    return render_template("produtos.html", catalogo=catalogo)

if __name__ == "__main__":
    app.run(debug=True)
    