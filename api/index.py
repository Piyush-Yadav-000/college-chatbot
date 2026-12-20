
document.addEventListener("DOMContentLoaded", () => {

    const chatForm = document.getElementById("chat-form");
    const userInput = document.getElementById("user-input");
    const chatMessages = document.getElementById("chat-messages");
    const sendButton = document.getElementById("send-button");

    // Add message to chat window
    function addMessage(message, sender) {

        const messageDiv = document.createElement("div");

        messageDiv.classList.add(
            "message",
            sender === "user" ? "user-message" : "bot-message"
        );

        // Prevent HTML injection
        messageDiv.textContent = message;

        chatMessages.appendChild(messageDiv);

        // Scroll to latest message
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // Show typing indicator
    function showTyping() {

        const typingDiv = document.createElement("div");

        typingDiv.id = "typing-indicator";
        typingDiv.classList.add("message", "bot-message");
        typingDiv.textContent = "Typing...";

        chatMessages.appendChild(typingDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // Remove typing indicator
    function hideTyping() {

        const typingDiv = document.getElementById("typing-indicator");

        if (typingDiv) {
            typingDiv.remove();
        }
    }

    // Send message to Flask backend
    async function sendMessage(message) {

        if (!message || !message.trim()) {
            return;
        }

        message = message.trim();

        if (message.length > 500) {
            addMessage("Message cannot exceed 500 characters.", "bot");
            return;
        }

        // Display user message
        addMessage(message, "user");

        // Clear input
        userInput.value = "";

        // Disable button
        sendButton.disabled = true;

        showTyping();

        try {

            const response = await fetch("/api/get", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    msg: message
                })

            });

            const data = await response.json();

            hideTyping();

            if (!response.ok) {
                throw new Error(
                    data.error || "Unable to get response from server."
                );
            }

            // Display chatbot response
            addMessage(data.response, "bot");

        } catch (error) {

            hideTyping();

            console.error("Chatbot error:", error);

            addMessage(
                "Sorry, something went wrong. Please try again later.",
                "bot"
            );

        } finally {

            sendButton.disabled = false;
            userInput.focus();

        }
    }

    // Handle form submission
    chatForm.addEventListener("submit", (event) => {

        event.preventDefault();

        const message = userInput.value.trim();

        sendMessage(message);

    });

    // Optional: Enter key support
    userInput.addEventListener("keydown", (event) => {

        if (event.key === "Enter" && !event.shiftKey) {

            event.preventDefault();

            chatForm.requestSubmit();

        }

    });

});
