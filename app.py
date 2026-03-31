from flask import Flask, render_template, request, redirect
import csv
from datetime import datetime

app = Flask(__name__)
FILE = "picarponto.csv"

# Função para carregar dados
def carregar_dados():
    dados = []
    try:
        with open(FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                dados.append(row)
    except UnicodeDecodeError:
        # tenta outro encoding
        with open(FILE, newline="", encoding="latin-1") as f:
            reader = csv.DictReader(f)
            for row in reader:
                dados.append(row)
    except FileNotFoundError:
        pass
    return dados


# Função para guardar dados
def guardar_dados(dados):
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["Tipo","Data","Hora"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(dados)

@app.route("/", methods=["GET", "POST"])
def index():
    dados = carregar_dados()
    if request.method == "POST":
        tipo = request.form.get("tipo")
        data = datetime.now().strftime("%d/%m/%Y")
        hora = datetime.now().strftime("%H:%M:%S")
        dados.append({"Tipo": tipo, "Data": data, "Hora": hora})
        guardar_dados(dados)
        return redirect("/")
    return render_template("index.html", dados=dados)

@app.route("/apagar/<int:index>")
def apagar(index):
    dados = carregar_dados()
    if 0 <= index < len(dados):
        dados.pop(index)
        guardar_dados(dados)
    return redirect("/")

if __name__ == "__main__":
        import os

        port = int(os.environ.get("PORT", 5000))
        app.run(host="0.0.0.0", port=port)
