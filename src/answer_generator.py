
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.guardrails import (
    detect_prompt_injection,
    validate_request
)


ABSTAIN_MESSAGE = (
    "I couldn't find sufficient information in our "
    "help centre to answer this question accurately."
)

# Initial sentence relevance threshold.
SENTENCE_THRESHOLD = 0.08

# Maximum number of sentences in one answer.
MAX_SENTENCES = 4


def clean_sentence(sentence):
    """Remove Markdown formatting and unnecessary whitespace."""

    sentence = re.sub(r"[*_`#]", "", sentence)
    sentence = re.sub(r"\s+", " ", sentence)

    return sentence.strip()


def extract_sentences(content):
    """Split article content into individual sentences."""

    # Split at sentence-ending punctuation.
    sentences = re.split(
        r'(?<=[.!?])\s+|\n+',
        content
    )

    cleaned = []

    for sentence in sentences:

        sentence = clean_sentence(sentence)

        # Ignore very short or empty text.
        if len(sentence.split()) >= 4:
            cleaned.append(sentence)

    return cleaned


def generate_answer(question, retrieved_articles):
    """
    Generate an extractive answer using retrieved articles.

    Returns:
        {
            "answer": "...",
            "article_ids": ["A01", "A02"],
            "answered": True
        }
    """

    # Step 1: Check for prompt injection.
    if detect_prompt_injection(question):

        return {
            "answer": (
                "I can only assist with questions about "
                "Hearth Fibre's documented services and policies."
            ),
            "article_ids": [],
            "answered": False
        }

    # Step 2: Validate retrieved articles.
    validation = validate_request(
        question,
        retrieved_articles
    )

    if not validation["allowed"]:

        return {
            "answer": ABSTAIN_MESSAGE,
            "article_ids": [],
            "answered": False
        }

    # Step 3: Extract sentences from retrieved articles.
    candidate_sentences = []

    for article in retrieved_articles:

        sentences = extract_sentences(
            article["content"]
        )

        for sentence in sentences:

            candidate_sentences.append({
                "text": sentence,
                "article_id": article["article_id"],
                "article_score": article["score"]
            })

    if not candidate_sentences:

        return {
            "answer": ABSTAIN_MESSAGE,
            "article_ids": [],
            "answered": False
        }

    # Step 4: Calculate sentence-level similarity.
    sentence_texts = [
        item["text"] for item in candidate_sentences
    ]

    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2),
        sublinear_tf=True
    )

    try:

        sentence_vectors = vectorizer.fit_transform(
            [question] + sentence_texts
        )

        similarities = cosine_similarity(
            sentence_vectors[0:1],
            sentence_vectors[1:]
        ).flatten()

    except ValueError:

        return {
            "answer": ABSTAIN_MESSAGE,
            "article_ids": [],
            "answered": False
        }

    # Step 5: Rank sentences by similarity.
    ranked_indices = similarities.argsort()[::-1]

    selected_sentences = []
    used_article_ids = set()

    for index in ranked_indices:

        score = float(similarities[index])

        if score < SENTENCE_THRESHOLD:
            continue

        item = candidate_sentences[index]

        # Avoid duplicate sentences.
        if item["text"] in [
            s["text"] for s in selected_sentences
        ]:
            continue

        selected_sentences.append(item)

        used_article_ids.add(item["article_id"])

        if len(selected_sentences) >= MAX_SENTENCES:
            break

    # Step 6: Abstain if no sufficient sentence is found.
    if not selected_sentences:

        return {
            "answer": ABSTAIN_MESSAGE,
            "article_ids": [],
            "answered": False
        }

    # Step 7: Construct the answer from source sentences.
    answer = " ".join(
        item["text"] for item in selected_sentences
    )

    article_ids = list(used_article_ids)

    return {
        "answer": answer,
        "article_ids": article_ids,
        "answered": True
    }


# Test answer generator
if __name__ == "__main__":

    from src.data_loader import load_articles
    from src.retriever import ArticleRetriever

    print("\n================================")
    print("       ANSWER GENERATOR TEST")
    print("================================")

    articles = load_articles()

    retriever = ArticleRetriever(
        articles,
        top_k=3,
        threshold=0.12
    )

    question = input(
        "\nEnter customer question: "
    )

    retrieved = retriever.retrieve(question)

    result = generate_answer(
        question,
        retrieved
    )

    print("\n--- GENERATED ANSWER ---")

    print("Answer:", result["answer"])

    print(
        "Article IDs:",
        ";".join(result["article_ids"])
    )

    print(
        "Answered:",
        result["answered"]
    )

    print("\n================================")
    print("          TEST COMPLETE")
    print("================================")
