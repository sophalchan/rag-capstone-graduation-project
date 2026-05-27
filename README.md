# Advanced RAG Capstone Syllabus Project

Semester-long graduation project specification for final-year AI Engineering teams (3-4 students), focused on building and comparing:

1. Naive RAG baseline
2. Advanced RAG (query rewriting, hybrid retrieval, reranking)
3. Modular GraphRAG (knowledge graph + vector retrieval)

## Project contents

- `src/capstone_syllabus.py` - syllabus/specification generator
- `scripts/generate_syllabus.py` - writes final document
- `outputs/GRADUATION_PROJECT_SYLLABUS.md` - generated final specification

## Generate syllabus

```bash
cd projects/rag-capstone-graduation-project
python scripts/generate_syllabus.py
```

## Scope and rigor

The specification enforces:

- multimodal ingestion (PDF text, tables, charts/OCR)
- hybrid dense+sparse retrieval
- Neo4j graph storage with GraphRAG planning
- strict Ragas/TruLens quantitative evaluation
- 16-week milestone structure and grading rubric

## Suggested technology stack

- Orchestration: LangChain or LlamaIndex
- Vector DB: Milvus or Qdrant
- Sparse search: BM25 / Elasticsearch
- Reranking: Cross-encoders or Cohere Rerank
- Knowledge Graph: Neo4j

**Author:** Sophal Chan
