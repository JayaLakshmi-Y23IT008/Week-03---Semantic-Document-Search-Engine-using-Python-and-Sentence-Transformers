
from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def generate_embedding(text):
    model = SentenceTransformer(MODEL_NAME)

    embedding = model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding


if __name__ == "__main__":
    sample_text = "Learn Python programming basics"

    vector = generate_embedding(sample_text)

    print("Model:", MODEL_NAME)
    print("Embedding dimensions:", len(vector))
    print("Embedding generated successfully.")
