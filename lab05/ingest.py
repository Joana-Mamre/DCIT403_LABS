"""Load clinic documents, split them into overlapping chunks, and store them in Chroma."""

import argparse
from pathlib import Path

import chromadb

ROOT = Path(__file__).resolve().parent
DOCS_DIR = ROOT / "docs"
DB_DIR = ROOT / "db"
COLLECTION_NAME = "clinic"


def split(
    text: str, size: int = 500, overlap: int = 100, source: str = ""
) -> list[dict[str, str]]:
    """Split text into character windows, retaining source and overlap metadata."""
    if size <= 0:
        raise ValueError("size must be greater than zero")
    if overlap < 0 or overlap >= size:
        raise ValueError("overlap must be between zero and size - 1")

    chunks = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        chunk_text = text[start:end].strip()
        if chunk_text:
            chunks.append({"text": chunk_text, "source": source})
        if end == len(text):
            break
        start = end - overlap
    return chunks


def load_documents(size: int = 500, overlap: int = 100) -> list[dict[str, str]]:
    """Read every Markdown and text document and return its chunks."""
    documents = sorted(
        path for path in DOCS_DIR.iterdir()
        if path.is_file() and path.suffix.lower() in {".md", ".txt"}
    )
    chunks = []
    for path in documents:
        document_chunks = split(
            path.read_text(encoding="utf-8"),
            size=size,
            overlap=overlap,
            source=path.name,
        )
        print(f"{path.name}: {len(document_chunks)} chunks")
        chunks.extend(document_chunks)
    return chunks


def ingest(size: int = 500, overlap: int = 100) -> int:
    """Replace the clinic collection with chunks from the current documents."""
    chunks = load_documents(size=size, overlap=overlap)
    client = chromadb.PersistentClient(path=str(DB_DIR))
    collection = client.get_or_create_collection(COLLECTION_NAME)

    old_ids = collection.get(include=[])["ids"]
    if old_ids:
        collection.delete(ids=old_ids)

    if chunks:
        collection.upsert(
            ids=[f"{chunk['source']}-{index}" for index, chunk in enumerate(chunks)],
            documents=[chunk["text"] for chunk in chunks],
            metadatas=[{"source": chunk["source"]} for chunk in chunks],
        )

    count = collection.count()
    print(f"{count} chunks stored")
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, default=500, help="chunk size in characters")
    parser.add_argument(
        "--overlap", type=int, default=100, help="overlap in characters"
    )
    args = parser.parse_args()
    ingest(size=args.size, overlap=args.overlap)


if __name__ == "__main__":
    main()
