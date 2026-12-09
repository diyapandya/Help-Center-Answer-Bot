// =====================================
// 1. ELEMENTS
// =====================================

const messages = document.getElementById("messages");
const chatForm = document.getElementById("chatForm");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");

const charCount = document.getElementById("charCount");
let quickReplies = document.getElementById("quickReplies");

const resetChat = document.getElementById("resetChat");
const resetChatHeader = document.getElementById("resetChatHeader");

let isLoading = false;

// =====================================
// 2. MESSAGE FUNCTIONS
// =====================================

function addUserMessage(text) {
  const message = document.createElement("div");

  message.className = "user-message";

  const bubble = document.createElement("div");

  bubble.className = "user-bubble";
  bubble.textContent = text;

  message.appendChild(bubble);
  messages.appendChild(message);

  scrollBottom();
}

function addBotMessage(text, articleIds = []) {
  const message = document.createElement("div");

  message.className = "bot-message";

  const avatar = document.createElement("div");

  avatar.className = "mini-avatar";
  avatar.textContent = "H";

  const content = document.createElement("div");

  content.className = "message-content";

  const sender = document.createElement("span");

  sender.className = "sender";
  sender.textContent = "Hearth AI";

  const bubble = document.createElement("div");

  bubble.className = "bubble bot-bubble";
  bubble.textContent = text;

  content.appendChild(sender);
  content.appendChild(bubble);

  if (articleIds.length > 0) {
    const sourceBox = document.createElement("div");
    sourceBox.className = "sources";

    const title = document.createElement("div");

    title.className = "source-title";
    title.textContent = "✦ SOURCE ARTICLES";

    const list = document.createElement("div");
    list.className = "source-list";

    articleIds.forEach((id) => {
      const tag = document.createElement("span");

      tag.className = "source-tag";
      tag.textContent = id;

      list.appendChild(tag);
    });

    sourceBox.appendChild(title);
    sourceBox.appendChild(list);

    content.appendChild(sourceBox);
  }

  message.appendChild(avatar);
  message.appendChild(content);

  messages.appendChild(message);

  scrollBottom();
}

function scrollBottom() {
  messages.scrollTop = messages.scrollHeight;
}

// =====================================
// 3. TYPING INDICATOR
// =====================================

function showTyping() {
  const typing = document.createElement("div");

  typing.className = "bot-message";
  typing.id = "typingIndicator";

  typing.innerHTML = `
        <div class="mini-avatar">H</div>
        <div class="message-content">
            <span class="sender">Hearth AI</span>
            <div class="bubble bot-bubble typing">
                <span></span><span></span><span></span>
            </div>
        </div>
    `;

  messages.appendChild(typing);

  scrollBottom();
}

function hideTyping() {
  const typing = document.getElementById("typingIndicator");

  if (typing) typing.remove();
}

// =====================================
// 4. SEND MESSAGE
// =====================================

async function sendQuestion(question) {
  question = question.trim();

  if (!question || isLoading) return;

  addUserMessage(question);

  userInput.value = "";
  userInput.style.height = "auto";

  charCount.textContent = "0/1000";

  isLoading = true;
  sendBtn.disabled = true;
  userInput.disabled = true;

  showTyping();

  try {
    const response = await fetch("/api/chat", {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        question: question,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Could not connect to support.");
    }

    if (typeof data.answer !== "string") {
      throw new Error("Invalid server response.");
    }

    let articleIds = [];

    if (Array.isArray(data.article_ids)) {
      articleIds = data.article_ids;
    } else if (typeof data.article_ids === "string") {
      articleIds = data.article_ids.split(";").filter(Boolean);
    }

    hideTyping();

    addBotMessage(data.answer, articleIds);
  } catch (error) {
    hideTyping();

    addBotMessage(`${error.message} You can try again, or ask me something else.`);

    console.error("Chat error:", error);
  } finally {
    isLoading = false;
    sendBtn.disabled = false;
    userInput.disabled = false;
    userInput.focus();
  }
}

// =====================================
// 5. FORM SUBMISSION
// =====================================

chatForm.addEventListener("submit", (event) => {
  event.preventDefault();

  sendQuestion(userInput.value);
});

// =====================================
// 6. ENTER KEY
// =====================================

userInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();

    chatForm.requestSubmit();
  }
});

// =====================================
// 7. CHARACTER COUNTER
// =====================================

userInput.addEventListener("input", () => {
  userInput.style.height = "auto";

  userInput.style.height = Math.min(userInput.scrollHeight, 95) + "px";

  charCount.textContent = `${userInput.value.length}/1000`;
});

// =====================================
// 8. QUICK REPLIES
// =====================================

quickReplies.addEventListener("click", (event) => {
  const button = event.target.closest("button");

  if (!button) return;

  sendQuestion(button.dataset.question);
});

// =====================================
// 9. RESET CONVERSATION
// =====================================

function resetConversation() {
  if (isLoading) return;

  messages.innerHTML = `
        <div class="date-label">TODAY</div>

        <div class="bot-message">
            <div class="mini-avatar">H</div>
            <div class="message-content">
                <span class="sender">Hearth AI</span>
                <div class="bubble bot-bubble">
                    Hey there! 👋 Welcome to Hearth Fibre. I can help with your broadband plans, payments, internet issues and more. What would you like to know?
                </div>
            </div>
        </div>

        <div class="quick-replies" id="quickReplies">
            <button data-question="What broadband plans do you offer?">Broadband plans</button>
            <button data-question="How can I troubleshoot my internet connection?">Internet issues</button>
            <button data-question="How can I make a payment?">Payments</button>
            <button data-question="How can I contact customer support?">Support</button>
        </div>
    `;

  // Reconnect quick reply listener after rebuilding HTML
  quickReplies = document.getElementById("quickReplies");

  userInput.value = "";
  userInput.disabled = false;
  userInput.style.height = "auto";

  charCount.textContent = "0/1000";

  userInput.focus();
}

resetChat.addEventListener("click", resetConversation);

resetChatHeader.addEventListener("click", resetConversation);

// =====================================
// 10. CATEGORY QUERY FROM URL
// =====================================

const params = new URLSearchParams(window.location.search);

const topic = params.get("topic");

const topicQuestions = {
  internet: "How can I troubleshoot my internet connection?",
  plans: "What broadband plans do you offer?",
  payments: "How can I make a payment?",
  support: "How can I contact customer support?",
};

if (topic && topicQuestions[topic]) {
  sendQuestion(topicQuestions[topic]);
}
