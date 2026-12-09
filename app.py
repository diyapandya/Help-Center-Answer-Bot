
from flask import Flask, render_template, request, jsonify

from src.data_loader import load_articles
from src.retriever import ArticleRetriever
from src.answer_generator import generate_answer


app = Flask(__name__)

# Load articles and initialize the retrieval engine once.
articles = None
retriever = None
initialization_error = None


def initialize_bot():

    global articles, retriever, initialization_error

    if retriever is not None:
        return

    if initialization_error is not None:
        raise RuntimeError(initialization_error)

    try:

        print("Loading Hearth Fibre help-centre articles...")

        articles = load_articles()

        retriever = ArticleRetriever(
            articles,
            top_k=3,
            threshold=0.12
        )

        print(f"Loaded {len(articles)} articles.")
        print("Hearth AI is ready!")

    except Exception as error:

        initialization_error = str(error)

        print("Bot initialization failed:", error)

        raise


# =====================================
# 1. LANDING PAGE
# =====================================

@app.route("/")
def home():

    return render_template("index.html")


# =====================================
# 2. CHATBOT PAGE
# =====================================

@app.route("/chat")
def chat():

    return render_template("chat.html")


# =====================================
# 3. CHAT API
# =====================================

@app.route("/api/chat", methods=["POST"])
def chat_api():

    try:

        data = request.get_json(silent=True) or {}

        question = data.get("question", "")

        if not isinstance(question, str):
            return jsonify({
                "error": "Invalid question."
            }), 400

        question = question.strip()

        if not question:
            return jsonify({
                "error": "Please enter a question."
            }), 400

        if len(question) > 1000:
            return jsonify({
                "error": "Question is too long."
            }), 400

        # Initialize the retrieval system if needed.
        initialize_bot()

        # Retrieve relevant articles.
        retrieved_articles = retriever.retrieve(question)

        # Generate grounded answer.
        result = generate_answer(
            question,
            retrieved_articles
        )

        return jsonify({
            "answer": result["answer"],
            "article_ids": result["article_ids"],
            "answered": result["answered"]
        })

    except Exception as error:

        app.logger.exception("Chat API error")

        return jsonify({
            "error": "Unable to process your question right now."
        }), 500


# =====================================
# 4. HEALTH CHECK
# =====================================

@app.route("/health")
def health():

    return jsonify({
        "status": "running",
        "service": "Hearth Fibre Help Centre"
    })


# =====================================
# 5. RUN APPLICATION
# =====================================

if __name__ == "__main__":

    print("\n================================")
    print("       HEARTH FIBRE AI")
    print("================================")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
