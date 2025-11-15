# app/backend/core/essay_grading_system/embed_essay_node.py
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
from utils.logger import Color, logger

from .types import EssayGradingState


def embed_essay_node(state: EssayGradingState) -> EssayGradingState:
    if "chunks" not in state or not state["chunks"]:
        state["vectorstore"] = None
        return state
    embedder = OllamaEmbeddings(model="nomic-embed-text")
    vectorstore = FAISS.from_documents(state["chunks"], embedder)
    # Log vectorstore size
    logger.info(
        f"Vectorstore created successfully. "
        f"Index size: {Color.GREEN}{len(vectorstore.index_to_docstore_id)}{Color.RESET} vectors"
    )
    state["vectorstore"] = vectorstore
    return state
