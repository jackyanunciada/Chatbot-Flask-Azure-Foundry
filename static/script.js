async function enviarMensagem() {

    const campo = document.getElementById("mensagem");

    const texto = campo.value;

    if (texto.trim() === "") {
        return;
    }

    const chat = document.getElementById("chat");

    // Mensagem do usuário
    const usuario = document.createElement("div");

    usuario.className = "mensagem";

    usuario.style.background = "#3b82f6";

    usuario.style.marginLeft = "auto";

    usuario.style.marginBottom = "15px";

    usuario.innerHTML = texto;

    chat.appendChild(usuario);

    // Chama o Flask
    const resposta = await fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            mensagem: texto
        })
    });

    const dados = await resposta.json();

    // Resposta do bot
    const bot = document.createElement("div");

    bot.className = "mensagem bot";

    bot.innerHTML = dados.resposta;

    chat.appendChild(bot);

    campo.value = "";

}