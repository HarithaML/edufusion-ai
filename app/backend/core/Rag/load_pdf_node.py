# app/backend/core/load_pdf_node.py
from langchain_community.document_loaders import PyPDFLoader
from utils.logger import logger

from .types import RAGState


def load_pdf_node(state: RAGState) -> RAGState:
    file_path = state.get("file_path")
    if not isinstance(file_path, str):
        raise ValueError("file_path must be provided as a string in the state")

    try:
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        state["documents"] = documents
    except Exception as e:
        state["documents"] = []
        logger.error(f"Error loading PDF {file_path}: {e}")

    return state
