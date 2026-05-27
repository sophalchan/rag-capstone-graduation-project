from __future__ import annotations

from pathlib import Path
from textwrap import dedent


def build_syllabus_markdown() -> str:
    return dedent(
        """
        # Graduation Project Syllabus & Technical Specification
        ## Course: Advanced Retrieval-Augmented Generation (RAG) Systems Engineering

        ### 1) Project Title & Overview
        **Project Title:** *Enterprise-Grade Multi-Paradigm RAG: From Naive Baseline to Graph-Augmented Reasoning*

        This capstone challenges teams to design, implement, and rigorously evaluate a production-oriented Retrieval-Augmented Generation platform that evolves from baseline Naive RAG to advanced retrieval orchestration and GraphRAG. Students will address reliability failures that occur in high-stakes domains where generic LLM responses are insufficient, stale, or unverifiable. The project emphasizes grounded generation, retrieval quality, observability, and empirical validation under realistic constraints.

        The project is directly relevant to modern AI engineering practice in legal technology, biomedical intelligence, and financial analytics, where factual correctness and citation integrity are mission-critical. Teams must demonstrate that architectural improvements (query rewriting, pre-retrieval optimization, cross-encoder re-ranking, knowledge graph retrieval) measurably improve factuality and answer quality versus baseline systems. Final outputs are expected to be reproducible, testable, and deployment-ready.

        ---

        ### 2) Core Technical Architecture
        Teams must implement and compare three tiers:

        #### A. Naive RAG (Baseline)
        - Pipeline: `query -> embedding -> vector retrieval -> context stuffing -> generation`
        - Mandatory tools: LangChain or LlamaIndex, Qdrant or Milvus, OpenAI-compatible LLM endpoint
        - Baseline chunking: fixed-size chunk with overlap
        - Baseline retriever: top-k dense retrieval only
        - Baseline objective: establish performance floor for all metrics

        #### B. Advanced RAG
        - **Pre-retrieval optimization**
          - document cleaning, metadata normalization, semantic chunking, section-aware segmentation
          - domain taxonomy tags and source reliability weights
        - **Query rewriting**
          - HyDE, multi-query expansion, decomposition for multi-hop questions
          - intent classifier routes query to retrieval policy
        - **Re-ranking layer**
          - cross-encoder reranker (`bge-reranker`, `ms-marco`, or Cohere Rerank API)
          - reciprocal rank fusion (RRF) for dense + sparse blend
        - **Hybrid retrieval**
          - dense vector search + sparse BM25 keyword retrieval
        - **Answer synthesis constraints**
          - citation-required answer schema, confidence score, abstention policy

        #### C. Modular / Graph RAG
        - **Knowledge graph construction**
          - entity extraction, relation extraction, canonicalization, deduplication
          - graph store in Neo4j
        - **Dual retrieval plan**
          - vector retrieval from Milvus/Qdrant plus graph neighborhood traversal
          - relation-aware context packing for multi-hop reasoning
        - **GraphRAG orchestration**
          - planner module decides when to invoke vector-only, graph-only, or hybrid retrieval
          - module-level observability with latency, recall, and citation quality tracking

        ---

        ### 3) Suggested Domains / Datasets (Choose One)
        1. **Legal Compliance & Regulatory Interpretation**
           - Sources: SEC/FINRA guidance, GDPR/CCPA text, internal policy PDFs
           - Failure mode for base LLMs: outdated legal amendments, jurisdiction-specific nuance, citation risk
        2. **Medical Literature & Clinical Guidance**
           - Sources: PubMed abstracts, NCCN/WHO guidance, hospital policy protocols
           - Failure mode: hallucinated contraindications, outdated treatment pathways, missing evidence attribution
        3. **Financial Filings & Risk Intelligence**
           - Sources: SEC 10-K/10-Q, earnings calls, risk disclosures, macro bulletins
           - Failure mode: stale numbers, context fragmentation across filings, weak multi-document synthesis

        ---

        ### 4) Key Engineering Requirements
        #### Ingestion Pipeline
        - Must process multimodal enterprise documents:
          - PDFs (narrative text)
          - tables (financial/clinical indicators)
          - charts/figures (OCR + caption extraction)
        - Required components:
          - parsing (`unstructured`, `pymupdf`, `camelot`/`tabula`, OCR pipeline)
          - metadata schema (`doc_id`, `source_type`, `version`, `timestamp`, `jurisdiction`, `confidence`)
          - data quality checks and ingestion logs

        #### Storage & Retrieval
        - Vector DB: Milvus or Qdrant
        - Sparse retrieval: BM25 (`rank-bm25` or Elasticsearch/OpenSearch)
        - Graph DB: Neo4j for entities + relations
        - Must implement hybrid retrieval and demonstrate retrieval ablations

        #### Evaluation Framework
        - Required evaluation stack: Ragas and/or TruLens
        - Mandatory metrics:
          - Faithfulness
          - Answer Relevance
          - Context Precision
          - Context Recall (recommended)
        - Must include:
          - gold QA set (minimum 120 domain questions)
          - paired statistical comparison against baseline
          - failure taxonomy (retrieval miss, ranking miss, synthesis hallucination, citation mismatch)

        ---

        ### 5) Deliverables & Milestones (16 Weeks)
        #### Milestone 1 (Weeks 1–4): Research & Ingestion
        - domain framing, risk statement, literature review
        - data acquisition and licensing checks
        - multimodal ingestion pipeline v1
        - baseline dataset card + schema documentation
        - **Deliverable:** architecture proposal + ingestion demo + baseline corpus report

        #### Milestone 2 (Weeks 5–8): Advanced Pipeline Construction
        - Naive RAG baseline implemented end-to-end
        - advanced retrieval: query rewrite + hybrid search + reranking
        - initial API service with structured citations
        - **Deliverable:** baseline vs advanced prototype, latency and quality logs

        #### Milestone 3 (Weeks 9–12): Evaluation & Optimization
        - formal evaluation suite with Ragas/TruLens
        - ablations: no-rerank, no-rewrite, no-sparse, no-graph
        - graph extraction and GraphRAG integration
        - **Deliverable:** reproducible experiment report + metric dashboard

        #### Milestone 4 (Weeks 13–16): Final Deployment & Defense
        - hardening: caching, tracing, retries, prompt safety controls
        - deployment (Docker + CI pipeline)
        - technical paper and viva defense
        - **Deliverable:** production-style demo, source code, final report, oral defense

        ---

        ### 6) Grading Rubric (Team of 3–4 Students)
        - **Architecture & Technical Depth (30%)**
          - correctness of three-tier implementation, modularity, GraphRAG integration quality
        - **Code Quality & Engineering Practice (20%)**
          - testing, documentation, reproducibility, CI/CD, observability
        - **Evaluation Rigor (30%)**
          - metric validity, dataset quality, ablation depth, statistical comparisons, error analysis
        - **Final Presentation & Defense (20%)**
          - clarity, technical justification, demo robustness, Q&A performance

        **Minimum pass condition:** teams must show statistically and practically meaningful improvement from Naive RAG to Advanced/Graph RAG on at least two core quality metrics.
        """
    ).strip() + "\n"


def write_output(output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_syllabus_markdown(), encoding="utf-8")

