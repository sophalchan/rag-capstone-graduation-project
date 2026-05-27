from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import networkx as nx
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass
class Document:
    doc_id: str
    title: str
    category: str
    text: str

    @property
    def combined(self) -> str:
        return f"{self.title}. {self.category}. {self.text}"


class HybridRetriever:
    def __init__(self, data_path: str | Path):
        self.data_path = Path(data_path)
        self.documents = self._load_docs()
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.doc_matrix = self.vectorizer.fit_transform([d.combined for d in self.documents])
        self.doc_index = {d.doc_id: i for i, d in enumerate(self.documents)}
        self.graph = self._build_graph()

    def _load_docs(self) -> list[Document]:
        rows = json.loads(self.data_path.read_text(encoding="utf-8"))
        return [
            Document(
                doc_id=r["id"],
                title=r["title"],
                category=r["category"],
                text=r["text"],
            )
            for r in rows
        ]

    def _build_graph(self) -> nx.Graph:
        g = nx.Graph()
        for doc in self.documents:
            g.add_node(doc.doc_id, kind="document", label=doc.title, category=doc.category)
            g.add_node(doc.category, kind="category", label=doc.category)
            g.add_edge(doc.doc_id, doc.category, relation="belongs_to")
        return g

    def search(self, query: str, top_k: int = 4) -> list[dict]:
        q_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(q_vec, self.doc_matrix)[0]
        top_idx = np.argsort(scores)[::-1][:top_k]
        return [
            {
                "doc_id": self.documents[i].doc_id,
                "title": self.documents[i].title,
                "category": self.documents[i].category,
                "score": float(scores[i]),
                "text": self.documents[i].text,
            }
            for i in top_idx
        ]

    def graph_expand(self, hits: list[dict]) -> list[dict]:
        expanded = {h["doc_id"]: h for h in hits}
        for hit in hits:
            doc_id = hit["doc_id"]
            if doc_id not in self.graph:
                continue
            for neighbor in self.graph.neighbors(doc_id):
                node = self.graph.nodes[neighbor]
                if node.get("kind") == "category":
                    # pull another document from same category if available
                    for d in self.documents:
                        if d.category == neighbor and d.doc_id not in expanded:
                            expanded[d.doc_id] = {
                                "doc_id": d.doc_id,
                                "title": d.title,
                                "category": d.category,
                                "score": max(0.0, hit["score"] - 0.05),
                                "text": d.text,
                            }
                            break
        return sorted(expanded.values(), key=lambda x: x["score"], reverse=True)

