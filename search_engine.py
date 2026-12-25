
import json
import numpy as np
from sentence_transformers import SentenceTransformer


class SemanticDocumentSearch:
    def __init__(self, data_path="data/workshops.json"):
        # Load workshop records
        with open(data_path, "r", encoding="utf-8") as file:
            self.workshops = json.load(file)

        # Load the embedding model
        self.model_name = "sentence-transformers/all-MiniLM-L6-v2"
        self.model = SentenceTransformer(self.model_name)

        # Prepare searchable text
        self.documents = [
            f"{item['title']}. {item['description']}"
            for item in self.workshops
        ]

        # Generate document embeddings
        self.embeddings = self.model.encode(
            self.documents,
            normalize_embeddings=True
        )

        print(f"Loaded {len(self.workshops)} workshops.")
        print(f"Embedding model: {self.model_name}")

    def lexical_search(self, query):
        """Search using exact word overlap."""
        query_words = set(query.lower().split())
        results = []

        for workshop in self.workshops:
            searchable_text = (
                workshop["title"] + " " + workshop["description"]
            ).lower()

            document_words = set(searchable_text.split())
            score = len(query_words.intersection(document_words))

            results.append((workshop, score))

        return sorted(results, key=lambda item: item[1], reverse=True)

    def semantic_search(self, query, top_k=3):
        """Search using embedding similarity."""
        query_embedding = self.model.encode(
            [query],
            normalize_embeddings=True
        )[0]

        scores = np.dot(self.embeddings, query_embedding)

        ranked_indices = np.argsort(scores)[::-1][:top_k]

        results = []

        for index in ranked_indices:
            results.append(
                (self.workshops[index], float(scores[index]))
            )

        return results
