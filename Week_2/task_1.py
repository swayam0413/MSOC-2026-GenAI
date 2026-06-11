from sentence_transformers import SentenceTransformer
import numpy as np

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

sentence1 = input("Enter first sentence: ")
sentence2 = input("Enter second sentence: ")

embedding1 = model.encode(sentence1)
embedding2 = model.encode(sentence2)

# Manual cosine similarity
dot_product = np.dot(embedding1, embedding2)
norm_a = np.linalg.norm(embedding1)
norm_b = np.linalg.norm(embedding2)

similarity = dot_product / (norm_a * norm_b)

print(f"\nCosine Similarity: {similarity:.4f}")



# //Enter first sentence: i am swayam
# Enter second sentence: i am from surat

# Cosine Similarity: 0.3012