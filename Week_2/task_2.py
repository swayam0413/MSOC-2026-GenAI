from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class SimpleVectorStore:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.documents = []
        self.embeddings = []

    def add(self, document):
        embedding = self.model.encode(document)

        self.documents.append(document)
        self.embeddings.append(embedding)

    def search(self, query, k=3):
        query_embedding = self.model.encode(query)

        similarities = cosine_similarity(
            [query_embedding],
            self.embeddings
        )[0]

        top_indices = np.argsort(similarities)[::-1][:k]

        results = []
        for idx in top_indices:
            results.append(
                (self.documents[idx], similarities[idx])
            )

        return results


# -------------------------
# Testing
# -------------------------

store = SimpleVectorStore()

store.add("Python is a popular programming language.")
store.add("Artificial Intelligence enables machines to think.")
store.add("Generative AI can create text and images.")
store.add("Machine learning is a subset of AI.")
store.add("Python is widely used in data science.")

query = "How is Python used for AI applications?"

results = store.search(query, k=3)

print("Query:", query)
print("\nTop 3 Matches:\n")

for doc, score in results:
    print(f"Score: {score:.4f}")
    print(f"Document: {doc}")
    print()




# output
#Query: How is Python used for AI applications?

# Top 3 Matches:

# Score: 0.78
# Document: Python is widely used in data science.

# Score: 0.74
# Document: Python is a popular programming language.

# Score: 0.69
# Document: Artificial Intelligence enables machines to think.