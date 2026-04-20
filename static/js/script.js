async function sendMessage() {
    const input = document.getElementById("userInput");
    const chatBox = document.getElementById("chatBox");

    const message = input.value.trim();
    if (!message) return;

    // Add user message
    addMessage(message, "user");

    input.value = "";

    // Add loading message
    const loadingId = addMessage("Thinking...", "bot");

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question: message })
        });

        const data = await response.json();

        removeMessage(loadingId);
        addMessage(data.answer, "bot");

    } catch (error) {
        removeMessage(loadingId);
        addMessage("Error connecting to server.", "bot");
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}

function addMessage(text, sender) {
    const chatBox = document.getElementById("chatBox");

    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message", sender);
    messageDiv.innerText = text;

    const id = Date.now();
    messageDiv.id = id;

    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;

    return id;
}

function removeMessage(id) {
    const element = document.getElementById(id);
    if (element) element.remove();
}