# Multi-Stage RAG Assistant

Runnable Python project that compares **three retrieval styles** on the same knowledge base:

| Mode | What it does |
|------|----------------|
| **naive** | Search documents once, return top matches |
| **advanced** | Rewrite the question, search, then rerank results |
| **graph** | Advanced search + expand related docs via a small knowledge graph |

## Quick start

```bash
git clone https://github.com/sophalchan/rag-capstone-graduation-project.git
cd rag-capstone-graduation-project
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/run_demo.py
python app.py
```

```bash
curl -X POST http://localhost:8093/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"How to mitigate prompt injection in RAG?","mode":"graph"}'
```

## Project layout

| Path | Role |
|------|------|
| `data/knowledge_base.json` | 10 domain documents (security, AI/ML, IT, data science) |
| `src/retriever.py` | TF-IDF search + NetworkX graph |
| `src/pipeline.py` | Naive / advanced / graph orchestration |
| `scripts/run_demo.py` | Print answers for all three modes |
| `scripts/compare_modes.py` | JSON report comparing modes |
| `app.py` | Flask API on port **8093** |

**Author:** Sophal Chan
