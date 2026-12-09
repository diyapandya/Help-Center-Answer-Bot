
import pandas as pd
from pathlib import Path

from src.data_loader import load_articles, load_questions
from src.retriever import ArticleRetriever
from src.answer_generator import generate_answer


# Project directory
BASE_DIR = Path(__file__).resolve().parent

OUTPUT_FILE = BASE_DIR / "answers.csv"


def main():

    print("\n" + "=" * 45)
    print("       HEARTH FIBRE ANSWER BOT")
    print("=" * 45)

    # STEP 1: Load articles and questions
    print("\n[1/5] Loading input data...")

    articles = load_articles()
    questions = load_questions()

    print(f"Articles loaded: {len(articles)}")
    print(f"Questions loaded: {len(questions)}")

    # STEP 2: Initialize retriever
    print("\n[2/5] Initializing retrieval engine...")

    retriever = ArticleRetriever(
        articles,
        top_k=3,
        threshold=0.12
    )

    # STEP 3: Process customer questions
    print("\n[3/5] Processing customer questions...\n")

    results = []

    answered_count = 0
    unanswered_count = 0

    total = len(questions)

    for index, row in questions.iterrows():

        question_id = row["id"]
        question = row["question"]

        try:

            # Retrieve relevant articles
            retrieved_articles = retriever.retrieve(
                question
            )

            # Generate grounded answer
            result = generate_answer(
                question,
                retrieved_articles
            )

            answer = result["answer"]

            # Sort IDs for consistent CSV output
            article_ids = ";".join(
                sorted(set(result["article_ids"]))
            )

            if result["answered"]:
                answered_count += 1
                status = "ANSWERED"
            else:
                unanswered_count += 1
                status = "UNANSWERED"

        except Exception as error:

            # Fail safely instead of inventing an answer
            answer = (
                "I couldn't process this question "
                "reliably. Please contact customer support."
            )

            article_ids = ""

            unanswered_count += 1
            status = "ERROR"

            print(f"Error processing {question_id}: {error}")

        # Store final result
        results.append({
            "id": question_id,
            "answer": answer,
            "article_ids": article_ids
        })

        print(
            f"[{index + 1}/{total}] "
            f"{question_id} - {status}"
        )

    # STEP 4: Generate output CSV
    print("\n[4/5] Generating answers.csv...")

    output_df = pd.DataFrame(
        results,
        columns=["id", "answer", "article_ids"]
    )

    output_df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8"
    )

    # STEP 5: Final report
    print("\n[5/5] Processing completed!")

    print("\n" + "=" * 45)
    print("              FINAL REPORT")
    print("=" * 45)

    print(f"Total Questions : {total}")
    print(f"Answered        : {answered_count}")
    print(f"Could Not Answer: {unanswered_count}")

    print(f"\nOutput File: {OUTPUT_FILE.name}")

    print("\nCSV Columns:")
    print("1. id")
    print("2. answer")
    print("3. article_ids")

    print("\n" + "=" * 45)
    print("          PROJECT COMPLETED")
    print("=" * 45)


if __name__ == "__main__":
    main()
