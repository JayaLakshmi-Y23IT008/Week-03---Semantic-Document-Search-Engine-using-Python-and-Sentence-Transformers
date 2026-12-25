
import numpy as np
import os


def cosine_similarity(vector_a, vector_b):
    return np.dot(vector_a, vector_b) / (
        np.linalg.norm(vector_a) * np.linalg.norm(vector_b)
    )


def euclidean_distance(vector_a, vector_b):
    return np.linalg.norm(vector_a - vector_b)


def main():

    os.makedirs("outputs", exist_ok=True)

    A = np.array([1, 0])
    B = np.array([1, 1])
    C = np.array([0, 1])

    lines = []

    lines.append("COSINE SIMILARITY CALCULATIONS")
    lines.append("--------------------------------")

    result1 = cosine_similarity(A, B)
    result2 = cosine_similarity(A, C)

    lines.append(f"(1,0) vs (1,1): {result1:.4f}")
    lines.append(f"(1,0) vs (0,1): {result2:.4f}")

    query = np.array([1, 0])

    vectors = {
        "V1": np.array([1, 0]),
        "V2": np.array([0.8, 0.2]),
        "V3": np.array([0, 1])
    }

    lines.append("\nVECTOR SPACE COMPARISON")
    lines.append("------------------------")

    for name, vector in vectors.items():

        cosine = cosine_similarity(query, vector)
        distance = euclidean_distance(query, vector)

        lines.append(f"\n{name}: {vector}")
        lines.append(f"Cosine Similarity: {cosine:.4f}")
        lines.append(f"Euclidean Distance: {distance:.4f}")

    output = "\n".join(lines)

    print(output)

    with open("outputs/vector_results.txt", "w", encoding="utf-8") as file:
        file.write(output)

    print("\nResults saved to outputs/vector_results.txt")


if __name__ == "__main__":
    main()
