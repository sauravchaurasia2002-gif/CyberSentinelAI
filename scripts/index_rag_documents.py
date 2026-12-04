
from pathlib import Path

from backend.app.agents.openai_client import get_openai_client
import chromadb


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS_DIR = PROJECT_ROOT / "backend" / "app" / "rag" / "documents"

# ChromaDB connection
CHROMA_HOST = "localhost"
CHROMA_PORT = 8002
COLLECTION_NAME = "cybersentinel_knowledge"

# OpenAI embedding model
EMBEDDING_MODEL = "text-embedding-3-small"

# Chunk configuration
CHUNK_SIZE = 1200
CHUNK_OVERLAP = 200


def split_text(text):
    """Split document text into overlapping chunks."""
    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def main():
    print("Connecting to ChromaDB...")

    chroma_client = chromadb.HttpClient(
        host=CHROMA_HOST,
        port=CHROMA_PORT
    )

    collection = chroma_client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    print("Connected to collection:", collection.name)

    # Read Markdown documents
    documents = list(DOCUMENTS_DIR.glob("*.md"))

    if not documents:
        raise FileNotFoundError(
            f"No Markdown documents found in {DOCUMENTS_DIR}"
        )

    all_chunks = []
    all_ids = []
    all_metadatas = []

    for document_path in documents:
        print(f"Reading: {document_path.name}")

        text = document_path.read_text(encoding="utf-8")
        chunks = split_text(text)

        for index, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            all_ids.append(f"{document_path.stem}_{index}")

            all_metadatas.append({
                "source": document_path.name,
                "chunk": index
            })

    print("Documents found:", len(documents))
    print("Total chunks:", len(all_chunks))

    # Generate embeddings
    print("Generating OpenAI embeddings...")

    openai_client = get_openai_client()

    embeddings = []

    for start in range(0, len(all_chunks), 50):
        batch = all_chunks[start:start + 50]

        response = openai_client.embeddings.create(
            model=EMBEDDING_MODEL,
            input=batch
        )

        embeddings.extend(
            item.embedding for item in response.data
        )

    # Clear previous indexed records to avoid duplicates
    existing = collection.get(include=[])

    if existing["ids"]:
        collection.delete(ids=existing["ids"])

    # Store documents and vectors
    collection.add(
        ids=all_ids,
        documents=all_chunks,
        embeddings=embeddings,
        metadatas=all_metadatas
    )

    print("\nIndexing completed successfully!")
    print("Documents processed:", len(documents))
    print("Chunks stored:", collection.count())


if __name__ == "__main__":
    main()
