# app/backend/core/Rag/types.py
from typing import Any, List, Optional, TypedDict


class RAGState(TypedDict, total=False):
    file_path: str
    question: str
    use_groq: bool
    documents: List[Any]
    chunks: List[Any]
    vectorstore: Any
    faiss_path: str
    answer: Optional[str]
    sources: Optional[List[str]]
