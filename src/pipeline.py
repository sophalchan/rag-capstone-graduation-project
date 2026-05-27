from __future__ import annotations

from pathlib import Path

from .retriever import HybridRetriever

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "knowledge_base.json"

MODES = ("naive", "advanced", "graph")


def rewrite_query(query: str) -> str:
    q = query.strip()
    lower = q.lower()
    extras: list[str] = []
    if "incident" in lower:
        extras.extend(["checklist", "containment", "evidence"])
    if "rag" in lower or "retrieval" in lower:
        extras.extend(["citation", "grounding", "observability"])
    if "ad" in lower or "active directory" in lower:
        extras.extend(["access control", "offboarding", "groups"])
    if extras:
        return q + " " + " ".join(extras)
    return q


def rerank(query: str, hits: list[dict]) -> list[dict]:
    q_terms = set(query.lower().split())
    for h in hits:
        text = f"{h['title']} {h['text']}".lower()
        overlap = sum(1 for t in q_terms if t in text)
        h["rerank_score"] = round(h["score"] + overlap * 0.02, 4)
    return sorted(hits, key=lambda x: x["rerank_score"], reverse=True)


def build_answer(query: str, contexts: list[dict]) -> str:
    if not contexts:
        return "No strong match found in the knowledge base. Try rephrasing your question."
    lines = [f"Based on your question about “{query}”, here is what the documents support:"]
    for i, c in enumerate(contexts[:3], 1):
        snippet = c["text"][:180].rstrip() + ("…" if len(c["text"]) > 180 else "")
        lines.append(f"{i}. **{c['title']}** ({c['category']}): {snippet}")
    return "\n".join(lines)


def ask(query: str, mode: str = "advanced") -> dict:
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")

    retriever = HybridRetriever(DATA)
    effective = query
    if mode in ("advanced", "graph"):
        effective = rewrite_query(query)

    hits = retriever.search(effective, top_k=4)

    if mode == "naive":
        return {
            "mode": mode,
            "query": query,
            "effective_query": query,
            "answer": build_answer(query, hits),
            "sources": [{k: v for k, v in h.items() if k != "rerank_score"} for h in hits],
        }

    hits = rerank(effective, hits)
    if mode == "graph":
        hits = retriever.graph_expand(hits)
        hits = rerank(effective, hits)

    return {
        "mode": mode,
        "query": query,
        "effective_query": effective,
        "answer": build_answer(query, hits),
        "sources": hits[:4],
    }
