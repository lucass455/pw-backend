from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="Meu Site com CSS",
        mensagem="Estilização carregada diretamente da pasta Static.",
        autor="Lucas M. Blume" 
    )

if __name__ == "__main__":
    app.run(debug=True)