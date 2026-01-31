async function generate(type) {
    const industry = document.getElementById("industry").value;
    const tone = document.getElementById("tone").value;
    const resultDiv = document.getElementById("result");

    resultDiv.innerText = "Generating...";

    const response = await fetch("http://127.0.0.1:8000/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type, industry, tone })
    });

    const data = await response.json();
    resultDiv.innerText = data.output || "Error";
}

// ---------------- CHATBOT ----------------

async function sendMessage() {
    const input = document.getElementById("chatInput");
    const chatBox = document.getElementById("chatBox");
    const industry = document.getElementById("industry").value;
    const tone = document.getElementById("tone").value;

    const message = input.value.trim();
    if (!message) return;

    chatBox.innerHTML += `<div><b>You:</b> ${message}</div>`;
    input.value = "";

    const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message, industry, tone })
    });

    const data = await response.json();
    chatBox.innerHTML += `<div><b>BizForge AI:</b> ${data.reply}</div>`;
    chatBox.scrollTop = chatBox.scrollHeight;
}
