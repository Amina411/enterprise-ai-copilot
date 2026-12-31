
# Enterprise AI Copilot - RAG Engine
# Step 1: Document Chunking

from urllib import response


def chunk_text(text, chunk_size=300, overlap=50):
    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks

def create_embeddings(chunks):
    from openai import OpenAI    
    client = OpenAI()
    response = client.embeddings.create(
    model="text-embedding-3-small",
    input=chunks
    )
    return [item.embedding for item in response.data]