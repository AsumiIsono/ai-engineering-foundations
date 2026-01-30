"""
Minimal RAG example (illustrative).

This code demonstrates the basic structure of RAG:
1. Prepare documents
2. Embed and store them
3. Retrieve relevant context
4. Inject context into the prompt

This is NOT production code.
"""

from openai import OpenAI
import numpy as np

client = OpenAI()

# -------------------------
# 1. Documents (toy example)
# -------------------------
documents = [
    "RAG externalizes knowledge instead of embedding it in the model.",
    "Fine-tuning is costly and should be considered last.",
    "Prompt-only approaches are fast but fragile."
]

# -------------------------
# 2. Create embeddings
# -------------------------
def embed(text: str) -> np.ndarray:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return np.array(response.data[0].embedding)

doc_embeddings = [embed(doc) for doc in documents]

# -------------------------
# 3. Retrieve relevant chunks
# -------------------------
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def retrieve(query: str, k: int = 1):
    query_embedding = embed(query)
    scores = [
        cosine_similarity(query_embedding, emb)
        for emb in doc_embeddings
    ]
    top_indices = np.argsort(scores)[-k:]
    return [documents[i] for i in top_indices]

# -------------------------
# 4. Generate answer with context
# -------------------------
def answer(query: str):
    context = retrieve(query)
    prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{query}
"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    q = "When should fine-tuning be used?"
    print(answer(q))