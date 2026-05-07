const API_URL = "http://127.0.0.1:8000";

// -------- SUBIR PDF --------
async function uploadPDF() {
    const fileInput = document.getElementById("fileInput");

    if (!fileInput.files.length) {
        alert("Selecciona un archivo primero");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    try {
        const res = await fetch(`${API_URL}/upload`, {
            method: "POST",
            body: formData
        });

        if (!res.ok) throw new Error("Error al subir PDF");

        alert("PDF procesado correctamente");
    } catch (error) {
        console.error(error);
        alert("Error al subir PDF");
    }
}

// -------- AGREGAR MENSAJES AL CHAT --------
function addMessage(text, sender) {
    const chatBox = document.getElementById("chatBox");

    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message", sender);

    const icon = document.createElement("div");
    icon.classList.add("icon");

    const bubble = document.createElement("div");
    bubble.classList.add("bubble");
    bubble.innerText = text;

    messageDiv.appendChild(icon);
    messageDiv.appendChild(bubble);

    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// -------- HACER PREGUNTA --------
async function askQuestion() {
    const input = document.getElementById("question");
    const question = input.value.trim();

    if (!question) return;

    addMessage(question, "user");
    input.value = "";

    try {
        const res = await fetch(`${API_URL}/ask`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        if (!res.ok) throw new Error("Error en la respuesta");

        const data = await res.json();
        addMessage(data.answer, "bot");

    } catch (error) {
        console.error(error);
        addMessage("Error al obtener respuesta", "bot");
    }
}

// -------- EVENTOS --------
document.getElementById("uploadBtn").addEventListener("click", uploadPDF);
document.getElementById("sendBtn").addEventListener("click", askQuestion);

// Enviar con Enter
document.getElementById("question").addEventListener("keypress", function (e) {
    if (e.key === "Enter") {
        askQuestion();
    }
});