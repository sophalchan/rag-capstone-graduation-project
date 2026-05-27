"""Flask API — compare naive, advanced, and graph-augmented RAG."""

from __future__ import annotations

from flask import Flask, jsonify, request

from src.pipeline import MODES, ask

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "rag-capstone-graduation-project", "modes": list(MODES)})


@app.get("/modes")
def modes():
    return jsonify(
        {
            "modes": {
                "naive": "Single vector search, top-k passages, answer",
                "advanced": "Query rewrite + TF-IDF search + reranking",
                "graph": "Advanced retrieval + knowledge-graph neighborhood expansion",
            }
        }
    )


@app.post("/ask")
def do_ask():
    body = request.get_json(silent=True) or {}
    question = (body.get("question") or "").strip()
    mode = (body.get("mode") or "advanced").strip().lower()
    if not question:
        return jsonify({"error": "question is required"}), 400
    if mode not in MODES:
        return jsonify({"error": f"mode must be one of {list(MODES)}"}), 400
    try:
        return jsonify(ask(question, mode=mode))
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8093, debug=True)
