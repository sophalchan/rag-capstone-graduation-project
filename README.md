# Advanced RAG Capstone Syllabus Project

A **runnable** graduation-project guide for building AI systems that **search documents first, then answer**—with a full 16-week plan and one-command syllabus generation.

Three levels covered in the specification:

1. Basic search-and-answer (baseline)
2. Advanced search (better questions, keyword + meaning search, re-ranking)
3. Graph-style retrieval (facts linked in a knowledge map + search)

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
