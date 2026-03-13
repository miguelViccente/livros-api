import os 
from flask import Flask, jsonify

app = Flask(__name__)

livros = [
    {"nome": "o iluminado", "genero": "terror"},
    {"nome": "Authentic Games 1", "genero": "biografia"},
    {"nome": "1984", "genero": "suspense"}
]

@app.route("/livros", methods=["GET"])
def home():
    return jsonify({"mensagem": "API de Livros - Acesse /livros"})

@app.route("/", methods=["GET"])
def livros():
    return jsonify(livros)

if __name__ == "_main_":
    port = int(os.environ.get("PORT,",5000))
    app.run(host="0.0.0.0", port=port)