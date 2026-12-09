
import re
import pandas as pd
from pathlib import Path


# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

ARTICLES_DIR = BASE_DIR / "articles"
QUESTIONS_FILE = BASE_DIR / "questions.csv"


def load_articles():

    articles = []

    # Check whether articles folder exists
    if not ARTICLES_DIR.exists():
        raise FileNotFoundError(
            f"Articles folder not found: {ARTICLES_DIR}"
        )

    # Read all Markdown files
    article_files = sorted(ARTICLES_DIR.glob("*.md"))

    if not article_files:
        raise ValueError("No Markdown articles found.")

    for file_path in article_files:

        text = file_path.read_text(encoding="utf-8")

        # Extract article title
        title_match = re.search(
            r"^#\s+(.+)$",
            text,
            re.MULTILINE
        )

        # Extract article ID
        id_match = re.search(
            r"^Article:\s*(A\d+)\s*$",
            text,
            re.MULTILINE
        )

        # Extract last updated date
        date_match = re.search(
            r"^Last updated:\s*(\d{4}-\d{2}-\d{2})\s*$",
            text,
            re.MULTILINE
        )

        # Validate article metadata
        if not title_match or not id_match or not date_match:
            raise ValueError(
                f"Invalid article format: {file_path.name}"
            )

        # Extract article content
        content = text[
            date_match.end():
        ].strip()

        article = {
            "article_id": id_match.group(1),
            "title": title_match.group(1).strip(),
            "last_updated": date_match.group(1),
            "content": content
        }

        articles.append(article)

    print(f"Successfully loaded {len(articles)} articles.")

    return articles


def load_questions():

    # Check CSV file
    if not QUESTIONS_FILE.exists():
        raise FileNotFoundError(
            f"Questions file not found: {QUESTIONS_FILE}"
        )

    # Read customer questions
    df = pd.read_csv(QUESTIONS_FILE)

    # Validate required columns
    required_columns = ["id", "question"]

    if not all(col in df.columns for col in required_columns):
        raise ValueError(
            "questions.csv must contain id and question columns."
        )

    # Remove empty questions
    df = df.dropna(subset=["id", "question"]).copy()

    # Convert values to strings
    df["id"] = df["id"].astype(str).str.strip()
    df["question"] = df["question"].astype(str).str.strip()

    # Validate duplicate IDs
    if df["id"].duplicated().any():
        raise ValueError("Duplicate question IDs found.")

    print(f"Successfully loaded {len(df)} customer questions.")

    return df


# Test both functions
if __name__ == "__main__":

    print("\n================================")
    print("   HEARTH FIBRE DATA LOADER")
    print("================================\n")

    articles = load_articles()
    questions = load_questions()

    print("\n--- FIRST ARTICLE ---")

    print("Article ID:", articles[0]["article_id"])
    print("Title:", articles[0]["title"])
    print("Last Updated:", articles[0]["last_updated"])
    print("Content:", articles[0]["content"][:200])

    print("\n--- FIRST CUSTOMER QUESTION ---")

    print("Question ID:", questions.iloc[0]["id"])
    print("Question:", questions.iloc[0]["question"])

    print("\n================================")
    print("       DATA LOADING COMPLETE")
    print("================================")
