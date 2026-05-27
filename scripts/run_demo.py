#!/usr/bin/env python3
"""Demo all three RAG modes on one question."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.pipeline import ask

QUESTION = "How should teams handle the first hour of a security incident?"


def main():
    print(f"Question: {QUESTION}\n")
    for mode in ("naive", "advanced", "graph"):
        out = ask(QUESTION, mode=mode)
        print("=" * 60)
        print(f"MODE: {mode.upper()}")
        if out["effective_query"] != out["query"]:
            print(f"Rewritten query: {out['effective_query']}")
        print(out["answer"])
        if out["sources"]:
            top = out["sources"][0]
            print(f"\nTop source: {top['title']} (score {top.get('rerank_score', top['score']):.3f})")
        print()


if __name__ == "__main__":
    main()
