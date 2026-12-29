
from itertools import combinations
import numpy as np

from studybuddy.kb import get_embeddings

# Six test sentences
sentences = [
    "Artificial intelligence enables machines to perform human-like tasks.",
    "Machine learning allows computers to learn patterns from data.",
    "Deep learning uses neural networks to solve complex problems.",

    "Cricket is a popular sport played with a bat and ball.",
    "Gardening involves growing plants, flowers and vegetables.",
    "The Earth revolves around the Sun."
]

# Generate embeddings
embedding_model = get_embeddings()

vectors = embedding_model.embed_documents(sentences)

print("\nCOSINE SIMILARITY RESULTS")
print("=" * 60)

# Calculate cosine similarity for all 15 pairs
for i, j in combinations(range(len(sentences)), 2):

    vector1 = np.array(vectors[i])
    vector2 = np.array(vectors[j])

    similarity = np.dot(vector1, vector2) / (
        np.linalg.norm(vector1) * np.linalg.norm(vector2)
    )

    print(f"\nSentence {i + 1}: {sentences[i]}")
    print(f"Sentence {j + 1}: {sentences[j]}")
    print(f"Cosine Similarity: {similarity:.4f}")
