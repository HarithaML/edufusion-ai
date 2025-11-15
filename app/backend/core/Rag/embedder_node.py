# app/bakend/core/Rag/embedder_node.py
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
from utils.logger import logger

from .types import RAGState


def embedder_node(state: RAGState) -> RAGState:
    """Embeds chunks and stores FAISS index."""

    chunks = state.get("chunks")
    persist_path = "app/backend/vector_store/faiss_index"

    if not chunks:
        logger.error("Embedder: No chunks found in state.")
        return state

    try:
        embedding_model = OllamaEmbeddings(model="nomic-embed-text")
        vectorstore = FAISS.from_documents(chunks, embedding_model)
        vectorstore.save_local(persist_path)
        state["vectorstore"] = vectorstore
        state["faiss_path"] = persist_path
    except Exception as e:
        logger.error(f"Embedder Error: {e}")

    return state
