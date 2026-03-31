import numpy as np
from typing import List, Dict

class SimpleVectorStore:
    """
    A lightweight, in-memory vector store for demo purposes.
    Registers document chunks and provides basic keyword/semantic search mocks.
    """
    def __init__(self):
        self.documents = []

    def add_document(self, content: str, metadata: Dict = None):
        # In a real app, we would chunk and embed here.
        # For this demo, we'll store chunks and use keyword search as a proxy.
        chunks = [content[i:i+1000] for i in range(0, len(content), 800)]
        for chunk in chunks:
            self.documents.append({
                "content": chunk,
               "metadata": metadata or {}
            })

    def search(self, query: str, top_k: int = 3) -> List[str]:
        # Simple keyword-based 'relevance' ranking for the demo
        query_words = set(query.lower().split())
        results = []
        for doc in self.documents:
            score = sum(1 for word in query_words if word in doc["content"].lower())
            results.append((score, doc["content"]))
        
        results.sort(key=lambda x: x[0], reverse=True)
        return [content for score, content in results[:top_k] if score > 0]

vector_store = SimpleVectorStore()
