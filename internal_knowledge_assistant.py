"""Answer from documents the caller's role may read."""
from __future__ import annotations

def ask(question: str, docs: list[dict], role: str) -> dict:
    if not question.strip() or not role.strip():
        raise ValueError("question and role are required")
    visible = [doc for doc in docs if role in doc.get("roles", [])]
    words = set(question.lower().split())
    best = None
    best_score = 0
    for doc in visible:
        score = len(words & set(doc["text"].lower().split()))
        if score > best_score:
            best, best_score = doc, score
    if best is None or best_score < 2:
        return {"answer": None, "sources": []}
    return {"answer": best["text"], "sources": [best["id"]]}

def main() -> None:
    result = ask("What is the refund window?", [{"id": "a", "roles": ["staff"], "text": "The refund window is 30 days."}], "staff")
    print(result["sources"])

if __name__ == "__main__":
    main()
