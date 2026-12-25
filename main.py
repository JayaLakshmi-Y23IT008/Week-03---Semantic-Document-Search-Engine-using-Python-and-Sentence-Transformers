
import csv
import os

from search_engine import SemanticDocumentSearch


OUTPUT_DIR = "outputs"
EVALUATION_FILE = "evaluation.csv"
SIMILARITY_THRESHOLD = 0.40


def save_comparison(search_engine):

    queries = [
        "How can I create websites?",
        "I want to learn how to build web pages."
    ]

    lines = [
        "LEXICAL VS SEMANTIC SEARCH COMPARISON",
        "=" * 45
    ]

    for query in queries:

        lexical_results = search_engine.lexical_search(query)
        semantic_results = search_engine.semantic_search(query, top_k=3)

        lines.append(f"\nQUERY: {query}")

        lines.append("\nLEXICAL SEARCH:")
        for workshop, score in lexical_results[:3]:
            lines.append(
                f"{workshop['title']} | "
                f"Category: {workshop['category']} | Score: {score}"
            )

        lines.append("\nSEMANTIC SEARCH:")
        for workshop, score in semantic_results:
            lines.append(
                f"{workshop['title']} | "
                f"Category: {workshop['category']} | "
                f"Score: {score:.4f}"
            )

        lines.append(
            "\nExpected semantic result: Web Development Bootcamp"
        )

    lines.append(
        "\nOBSERVATION:\n"
        "Lexical search relies on exact word overlap and may fail "
        "when paraphrases use different words to express the same idea. "
        "Semantic search uses embeddings to identify similarity in meaning."
    )

    output = "\n".join(lines)

    print("\n" + output)

    with open(
        "outputs/search_comparison.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(output)

    print("\nComparison saved to outputs/search_comparison.txt")




def save_evaluation(search_engine):
    test_cases = [
        {
            "query": "How can I build websites?",
            "expected_category": "Web Development",
            "expected_display": "Yes"
        },
        {
            "query": "I want to understand artificial intelligence models.",
            "expected_category": "Artificial Intelligence",
            "expected_display": "Yes"
        },
        {
            "query": "How do I protect my online accounts?",
            "expected_category": "Cybersecurity",
            "expected_display": "Yes"
        },
        {
            "query": "What are the best restaurants for dinner?",
            "expected_category": "Unrelated",
            "expected_display": "No"
        }
    ]

    rows = []

    print("\n===== SEARCH EVALUATION =====")

    for number, test in enumerate(test_cases, start=1):

        results = search_engine.semantic_search(
            test["query"],
            top_k=1
        )

        workshop, score = results[0]

        decision = (
            "Yes" if score >= SIMILARITY_THRESHOLD else "No"
        )

        row = {
            "test_id": number,
            "query": test["query"],
            "expected_category": test["expected_category"],
            "actual_title": workshop["title"],
            "actual_category": workshop["category"],
            "similarity_score": round(score, 4),
            "display_decision": decision,
            "expected_display": test["expected_display"],
            "threshold": SIMILARITY_THRESHOLD
        }

        rows.append(row)

        print(f"\nTest {number}: {test['query']}")
        print("Retrieved:", workshop["title"])
        print("Category:", workshop["category"])
        print(f"Similarity: {score:.4f}")
        print("Display decision:", decision)

    with open(
        EVALUATION_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=rows[0].keys()
        )

        writer.writeheader()
        writer.writerows(rows)

    print("\nActual evaluation results saved to evaluation.csv")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    search_engine = SemanticDocumentSearch()

    while True:

        print("\n===== SEMANTIC DOCUMENT SEARCH ENGINE =====")
        print("1. Compare Lexical and Semantic Search")
        print("2. Run Search Evaluation")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            save_comparison(search_engine)

        elif choice == "2":
            save_evaluation(search_engine)

        elif choice == "3":
            print("Exiting application.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
