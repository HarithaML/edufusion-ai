# app/backend/core/essay_grading_system/load_essay_node.py
from langchain_community.document_loaders import (
    PyPDFLoader,
    UnstructuredWordDocumentLoader,
)
from utils.logger import logger

from .types import EssayGradingState


def load_essay_node(state: EssayGradingState) -> EssayGradingState:
    file_path = state.get("file_path")
    if not file_path or not isinstance(file_path, str):
        logger.error("No valid file_path provided in state.")
        state["essay_text"] = ""
        return state
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
    elif file_path.endswith(".docx"):
        loader = UnstructuredWordDocumentLoader(file_path)
    else:
        with open(file_path, "r") as f:
            text = f.read()
        state["essay_text"] = text
        return state

    documents = loader.load()
    text = " ".join([doc.page_content for doc in documents])
    state["essay_text"] = text
    return state
