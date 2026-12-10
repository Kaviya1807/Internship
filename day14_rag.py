from pathlib import Path
from sentence_transformers import SentenceTransformer
import numpy as np

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Documents folder
documents_path = Path("documents")

chunks = []
sources = []

# Read and split documents
for file in documents_path.glob("*.txt"):
    text = file.read_text(encoding="utf-8")

    words = text.split()

    for i in range(0, len(words), 50):
        chunk = " ".join(words[i:i + 50])

        if chunk:
            chunks.append(chunk)
            sources.append(file.name)

# Create embeddings
embeddings = model.encode(chunks)

print("Documents loaded:", len(list(documents_path.glob("*.txt"))))
print("Total chunks:", len(chunks))
print("Embeddings shape:", np.array(embeddings).shape)
print("RAG document processing completed!")
from sklearn.metrics.pairwise import cosine_similarity

def search_documents(question, top_k=3):
    question_embedding = model.encode([question])

    similarities = cosine_similarity(
        question_embedding,
        embeddings
    )[0]

    top_indices = [
    i for i in np.argsort(similarities)[::-1]
    if similarities[i] >= 0.35
][:top_k]

    results = []

    for index in top_indices:
        results.append({
            "source": sources[index],
            "similarity": round(float(similarities[index]), 3),
            "content": chunks[index]
        })

    return results
print("\nTesting RAG Search:")

results = search_documents("What are the scholarship eligibility rules?")

for item in results:
    print("Source:", item["source"])
    print("Similarity:", item["similarity"])
    print("Content:", item["content"])
    print("----------------")   