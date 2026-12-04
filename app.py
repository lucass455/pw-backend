from flask import Flask, render_template

app = Flask(__name__)
@app.route("/")
def turma():
    alunos = ["Ana", "Bruno", "Carlos", "Diana", "Paulo"]
    info = {
        "curso": "Programação web",
        "turno": "manhã",
        "total": len(alunos)
    }
    return render_template("turma.html", alunos=alunos, info=info)

if __name__ == "__main__":
    app.run(debug=True)