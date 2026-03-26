window.onload = function () {
    const chat = document.getElementById("chat");

    const mensagemInicial = document.createElement("div");
    mensagemInicial.classList.add("resposta");
    mensagemInicial.innerText = "Olá! Seja bem-vindo 👋 Como posso te ajudar?";

    chat.appendChild(mensagemInicial);
    chat.scrollTop = chat.scrollHeight;
};

const form = document.getElementById("form-chat");
const input = document.getElementById("mensagem");
const chat = document.getElementById("chat");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const mensagem = input.value.trim();

    if (mensagem === "") return;

    chat.innerHTML += `<div class="chat">${mensagem}</div>`;

    input.value = "";
    chat.scrollTop = chat.scrollHeight;

    try {
        const resposta = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ mensagem })
        });

        const data = await resposta.json();
        chat.innerHTML += `<div class="resposta">${data.resposta}</div>`;
        chat.scrollTop = chat.scrollHeight;
    } catch (erro) {
        chat.innerHTML += `<div class="resposta">Erro ao conectar com o servidor.</div>`;
    }
});