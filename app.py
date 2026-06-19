from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Configuração temporária em memória
configuracao_foundry = {
    "endpoint": "",
    "api_key": "",
    "deployment": ""
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/configuracao")
def configuracao():
    return render_template(
        "configuracao.html",
        config=configuracao_foundry
    )


@app.route("/salvar-configuracao", methods=["POST"])
def salvar_configuracao():

    dados = request.get_json()

    configuracao_foundry["endpoint"] = dados.get("endpoint", "")
    configuracao_foundry["api_key"] = dados.get("api_key", "")
    configuracao_foundry["deployment"] = dados.get("deployment", "")

    return jsonify({
        "sucesso": True,
        "mensagem": "Configuração salva com sucesso!"
    })


@app.route("/chat", methods=["POST"])
def chat():

    dados = request.get_json()

    mensagem = dados.get("mensagem", "")

    return jsonify({
        "resposta": f"Você disse: {mensagem}"
    })


if __name__ == "__main__":
    app.run(debug=True)