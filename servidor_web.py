# servidor_web.py
from flask import Flask, request, jsonify
from pyngrok import ngrok
import os

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return jsonify({"mensagem": "Aurora online e aguardando seu comando."})

@app.route("/comando", methods=["POST"])
def receber_comando():
    dados = request.json
    comando = dados.get("mensagem", "")
    print(f"Comando recebido: {comando}")
    # Aqui futuramente vamos conectar com o cérebro da IA
    resposta = f"Aurora recebeu: {comando}"
    return jsonify({"resposta": resposta})

if __name__ == "__main__":
    # Inicia o servidor Flask na porta 5000
    port = 5000
    public_url = ngrok.connect(port)
    print(f"🌍 Acesse remotamente: {public_url}")
    app.run(port=port)
