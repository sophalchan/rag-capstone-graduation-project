#!/usr/bin/env python3
"""Compare retrieval results across naive / advanced / graph."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.pipeline import ask

QUESTIONS = [
    "How should teams handle the first hour of a security incident?",
    "What governance is required for production RAG?",
    "How do we prioritize server tickets?",
]


def main():
    report = []
    for q in QUESTIONS:
        row = {"question": q, "modes": {}}
        for mode in ("naive", "advanced", "graph"):
            out = ask(q, mode=mode)
            row["modes"][mode] = {
                "top_title": out["sources"][0]["title"] if out["sources"] else None,
                "top_score": out["sources"][0].get("rerank_score", out["sources"][0]["score"])
                if out["sources"]
                else 0,
            }
        report.append(row)
    out_path = ROOT / "outputs" / "mode_comparison.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Wrote {out_path}")
    for row in report:
        print("\nQ:", row["question"][:60], "…")
        for m, v in row["modes"].items():
            print(f"  {m}: {v['top_title']} ({v['top_score']:.3f})")


if __name__ == "__main__":
    main()
