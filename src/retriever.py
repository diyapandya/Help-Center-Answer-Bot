
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ArticleRetriever:

    def __init__(self, articles, top_k=3, threshold=0.12):

        self.articles = articles
        self.top_k = top_k
        self.threshold = threshold

        # Combine article title and content
        self.documents = [
            article["title"] + " " + article["content"]
            for article in articles
        ]

        # Convert articles into TF-IDF vectors
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True
        )

        self.article_vectors = self.vectorizer.fit_transform(
            self.documents
        )

        print(
            f"Retriever initialized with "
            f"{len(self.articles)} articles."
        )

    def retrieve(self, question):

        # Convert customer question into TF-IDF vector
        question_vector = self.vectorizer.transform([question])

        # Calculate cosine similarity
        scores = cosine_similarity(
            question_vector,
            self.article_vectors
        ).flatten()

        # Get indices sorted by similarity
        ranked_indices = np.argsort(scores)[::-1]

        results = []

        for index in ranked_indices[:self.top_k]:

            score = float(scores[index])

            # Ignore irrelevant articles
            if score < self.threshold:
                continue

            article = self.articles[index]

            results.append({
                "article_id": article["article_id"],
                "title": article["title"],
                "content": article["content"],
                "last_updated": article["last_updated"],
                "score": round(score, 4)
            })

        return results


# Test the retriever
if __name__ == "__main__":

    from src.data_loader import load_articles

    print("\n================================")
    print("     ARTICLE RETRIEVER TEST")
    print("================================\n")

    articles = load_articles()

    retriever = ArticleRetriever(
        articles,
        top_k=3,
        threshold=0.12
    )

    test_question = input(
        "\nEnter a customer question: "
    )

    results = retriever.retrieve(test_question)

    print("\n--- RETRIEVED ARTICLES ---")

    if results:

        for article in results:

            print("\nArticle ID:", article["article_id"])
            print("Title:", article["title"])
            print("Similarity:", article["score"])
            print("Last Updated:", article["last_updated"])

    else:
        print("No relevant articles found.")

    print("\n================================")
