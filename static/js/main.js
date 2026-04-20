document.addEventListener('DOMContentLoaded', () => {
    const chatMessages = document.getElementById('chat-messages');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const clearBtn = document.getElementById('clear-chat');

    function appendMessage(role, content) {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message', role);
        
        const bubble = document.createElement('div');
        bubble.classList.add('bubble');
        bubble.textContent = content;
        
        messageDiv.appendChild(bubble);
        chatMessages.appendChild(messageDiv);
        
        // Scroll to bottom
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    async function sendMessage() {
        const query = userInput.value.trim();
        if (!query) return;

        // Add user message to UI
        appendMessage('user', query);
        userInput.value = '';

        // Add "thinking" state
        const thinkingDiv = document.createElement('div');
        thinkingDiv.classList.add('message', 'assistant', 'thinking');
        thinkingDiv.innerHTML = '<div class="bubble">Thinking...</div>';
        chatMessages.appendChild(thinkingDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ query: query })
            });

            const data = await response.json();
            thinkingDiv.remove();

            if (data.response) {
                appendMessage('assistant', data.response);
            } else if (data.error) {
                appendMessage('assistant', `Error: ${data.error}`);
            }
        } catch (error) {
            thinkingDiv.remove();
            appendMessage('assistant', "Sorry, I couldn't reach the server. Please check your connection.");
            console.error('Fetch error:', error);
        }
    }

    sendBtn.addEventListener('click', sendMessage);

    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    clearBtn.addEventListener('click', () => {
        chatMessages.innerHTML = `
            <div class="message assistant">
                <div class="bubble">Conversation cleared. How can I help you now?</div>
            </div>
        `;
    });
});
