import chromadb
from sentence_transformers import SentenceTransformer

# Initialize ChromaDB
client = chromadb.Client()
collection = client.get_or_create_collection("documents")

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def ask_question(question):
    try:
        query_embedding = model.encode(question).tolist()

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=7   # increase context
        )

        documents = results.get("documents", [])

        if not documents or len(documents[0]) == 0:
            return "No relevant information found."

        context_chunks = documents[0]

        # Join context
        context = " ".join(context_chunks)

        # Simple summarization logic
        sentences = context.split(". ")

        # Pick top relevant sentences
        summary = ". ".join(sentences[:5])

        return f"Summary:\n\n{summary}"

    except Exception as e:
        return f"Error: {str(e)}"