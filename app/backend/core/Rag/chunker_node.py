# app/backend/core/chunker_node.py

from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.config import CHUNK_OVERLAP, MAX_CHUNK_SIZE

from .types import RAGState


def chunker(state: RAGState) -> RAGState:
    """Split loaded documents into chunks."""

    documents = state.get("documents", None)
    if not documents:
        raise ValueError("No documents found in state for chunker.")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=MAX_CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )

    chunks = text_splitter.split_documents(documents)

    # return updated state
    return {
        **state,
        "chunks": chunks,
    }
