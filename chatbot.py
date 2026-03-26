from flask import Flask, render_template, request, jsonify, Response
import requests
import os
import time

app = Flask(__name__)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def chamar_openrouter(payload):
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json=payload,
        timeout=30
    )
    return response

def gerar_resposta(mensagem):
    if not OPENROUTER_API_KEY:
        return "Erro: a chave OPENROUTER_API_KEY não foi configurada."

    payload = {
        "model": "openrouter/free",
        "messages": [
            {"role": "system", "content": "Você é um assistente útil, direto e educado."},
            {"role": "user", "content": mensagem}
        ]
    }

    try:
        response = chamar_openrouter(payload)
        data = response.json()

        if response.status_code == 200:
            return data.get("choices", [{}])[0].get("message", {}).get("content", "Sem resposta da IA.")

        if response.status_code == 429:
            time.sleep(2)
            response = chamar_openrouter(payload)
            data = response.json()

            if response.status_code == 200:
                return data.get("choices", [{}])[0].get("message", {}).get("content", "Sem resposta da IA.")

            if "error" in data:
                return f"Erro na API: {data['error']['message']}"
            return "Erro: limite temporário atingido. Tente novamente em instantes."

        if "error" in data:
            return f"Erro na API: {data['error']['message']}"

        return f"Erro na API: {response.text}"

    except Exception as e:
        return f"Erro: {str(e)}"


@app.route("/")
def home():
    return render_template("chatbot.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data:
        return jsonify({"resposta": "Nenhum JSON enviado."}), 400

    mensagem = data.get("mensagem", "").strip()

    if not mensagem:
        return jsonify({"resposta": "Digite uma mensagem."}), 400

    resposta = gerar_resposta(mensagem)
    return jsonify({"resposta": resposta})


@app.route("/.well-known/appspecific/com.chrome.devtools.json")
def chrome_devtools():
    return Response(status=204)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)