"""Retrieval-augmented help-desk assistant for the fictional Asempa Clinic."""

import json
import os
import re
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from litellm import completion

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT.parent / ".env")

MODEL = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-20b")
DB_DIR = ROOT / "db"
MEMORY_FILE = ROOT / "memory.json"
COLLECTION_NAME = "clinic"
REFUSAL = "I don't have that information. Please call the clinic."
DEFAULT_USER = "demo_user"

REWRITE_PROMPT = """Rewrite the latest user question as one standalone question.
Use the conversation history only to resolve references such as "there" or
"Sunday". Preserve the user's intent, add no facts, and output only the question."""

ANSWER_PROMPT = """You are the Asempa Community Clinic help-desk assistant.
Answer only using the supplied context. Do not infer or invent clinic facts.
Every factual sentence must be directly supported by an explicit statement in
the context. Do not add general claims, reasons, benefits, or advice absent from
the context. Cite factual answers with the source filename in square brackets,
such as [opening_hours.md]. If the context does not answer the question, reply exactly:
"I don't have that information. Please call the clinic."
Use the user's saved preference only for presentation, never as evidence."""


def retrieve(question: str, k: int = 3) -> list[dict[str, object]]:
    """Return the closest clinic chunks with source filenames and distances."""
    if k <= 0:
        raise ValueError("k must be greater than zero")
    client = chromadb.PersistentClient(path=str(DB_DIR))
    collection = client.get_or_create_collection(COLLECTION_NAME)
    if collection.count() == 0:
        raise RuntimeError("No clinic chunks are stored. Run lab05/ingest.py first.")

    results = collection.query(query_texts=[question], n_results=k)
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]
    return [
        {"text": text, "source": metadata["source"], "distance": distance}
        for text, metadata, distance in zip(documents, metadatas, distances)
    ]


def _completion_text(response: object) -> str:
    message = response.choices[0].message
    if not message.content:
        raise RuntimeError("The model returned an empty response.")
    return str(message.content).strip()


def rewrite_question(question: str, history: list[dict[str, str]]) -> str:
    """Resolve follow-up references using conversation history before retrieval."""
    history_text = "\n".join(
        f"{message['role']}: {message['content']}" for message in history[-4:]
    ) or "(no previous conversation)"
    response = completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": REWRITE_PROMPT},
            {
                "role": "user",
                "content": f"Conversation history:\n{history_text}\n\n"
                f"Latest question:\n{question}",
            },
        ],
        temperature=0,
    )
    rewritten = _completion_text(response)
    if not rewritten:
        raise RuntimeError("The model returned an empty standalone question.")
    return rewritten


def _load_preference(user_id: str) -> str:
    """Load one non-sensitive preference, if present, for this local demo user."""
    if not MEMORY_FILE.exists():
        return "No saved preference."
    memory = json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
    user_memory = memory.get(user_id, {})
    if not isinstance(user_memory, dict):
        raise ValueError(f"Memory for {user_id!r} must be a JSON object.")
    preference = user_memory.get("preferred_language")
    return f"Preferred language: {preference}." if preference else "No saved preference."


def answer_with_context(
    question: str, history: list[dict[str, str]], chunks: list[dict[str, object]],
    preference: str,
) -> str:
    """Generate an answer from context and require citations from retrieved sources."""
    context = "\n\n".join(
        f"[{chunk['source']}]\n{chunk['text']}" for chunk in chunks
    ) or "(no retrieved context)"
    history_text = "\n".join(
        f"{message['role']}: {message['content']}" for message in history[-4:]
    ) or "(no previous conversation)"
    prompt = (
        f"Context:\n{context}\n\n"
        f"History:\n{preference}\n{history_text}\n\n"
        f"Question:\n{question}"
    )
    response = completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": ANSWER_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0,
    )
    answer = _completion_text(response)
    if answer == REFUSAL:
        return answer

    cited_sources = set(re.findall(r"\[([^\[\]]+\.(?:md|txt))\]", answer))
    available_sources = {str(chunk["source"]) for chunk in chunks}
    if not cited_sources or not cited_sources.issubset(available_sources):
        return REFUSAL
    return answer


class ClinicAgent:
    """A local conversation with short-term history and a saved preference."""

    def __init__(self, user_id: str = DEFAULT_USER) -> None:
        self.history: list[dict[str, str]] = []
        self.preference = _load_preference(user_id)

    def answer(self, question: str) -> str:
        rewritten = rewrite_question(question, self.history)
        chunks = retrieve(rewritten)
        answer = answer_with_context(
            question, self.history, chunks, self.preference
        )
        self.history.extend(
            [
                {"role": "user", "content": question},
                {"role": "assistant", "content": answer},
            ]
        )
        return answer


def main() -> None:
    agent = ClinicAgent()
    print("Asempa Community Clinic help desk. Type 'quit' to exit.")
    while True:
        try:
            question = input("\nYou: ").strip()
        except EOFError:
            break
        if question.casefold() in {"quit", "exit"}:
            break
        if question:
            print(f"Assistant: {agent.answer(question)}")


if __name__ == "__main__":
    main()
