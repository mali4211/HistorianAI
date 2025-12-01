const chatContainer = document.getElementById("chat-container");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const modeSelect = document.getElementById("mode");
const loadingIndicator = document.getElementById("loading-indicator");

// Change this if your backend runs on a different URL/port
const BACKEND_URL = "http://127.0.0.1:8000/chat";

function appendMessage(text, sender = "bot") {
  const row = document.createElement("div");
  row.classList.add("message-row", sender);

  const bubble = document.createElement("div");
  bubble.classList.add("message-bubble");

  const label = document.createElement("div");
  label.classList.add("message-label");
  label.textContent = sender === "user" ? "You" : "Historia";

  const content = document.createElement("div");
  content.textContent = text;

  bubble.appendChild(label);
  bubble.appendChild(content);
  row.appendChild(bubble);
  chatContainer.appendChild(row);

  chatContainer.scrollTop = chatContainer.scrollHeight;
}

async function sendMessage() {
  const message = userInput.value.trim();
  if (!message) return;

  appendMessage(message, "user");
  userInput.value = "";
  autoGrow(userInput);

  setLoading(true);

  const mode = modeSelect.value;

  try {
    const res = await fetch(BACKEND_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message, mode }),
    });

    if (!res.ok) {
      throw new Error(`Server error: ${res.status}`);
    }

    const data = await res.json();
    appendMessage(data.reply, "bot");
  } catch (err) {
    console.error(err);
    appendMessage("Sorry, I ran into an error talking to the server.", "bot");
  } finally {
    setLoading(false);
  }
}

function setLoading(isLoading) {
  if (isLoading) {
    loadingIndicator.classList.add("visible");
    sendBtn.disabled = true;
  } else {
    loadingIndicator.classList.remove("visible");
    sendBtn.disabled = false;
  }
}

function autoGrow(textarea) {
  textarea.style.height = "auto";
  textarea.style.height = Math.min(textarea.scrollHeight, 120) + "px";
}

// Event listeners
sendBtn.addEventListener("click", sendMessage);

userInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

userInput.addEventListener("input", () => autoGrow(userInput));

// Initial welcome message
appendMessage(
  "Hi, I’m Historia 👋\n\nAsk me about any historical event, figure, or period.\nYou can also switch modes at the top to roleplay with historical figures or explore alternate history scenarios.",
  "bot"
);
