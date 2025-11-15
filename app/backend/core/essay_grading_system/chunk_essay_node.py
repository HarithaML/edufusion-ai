# app/backend/core/essay_grading_system/chunk_essay_node.py
from langchain_classic.schema import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.logger import Color, logger

from .types import EssayGradingState


def chunk_essay_node(state: EssayGradingState) -> EssayGradingState:
    essay_text = state.get("essay_text", "")
    if not essay_text:
        state["chunks"] = []
        return state

    splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100)
    document = Document(page_content=essay_text)
    chunks = splitter.split_documents([document])
    state["chunks"] = chunks
    # Log chunk count
    logger.info(
        f"Chunking complete: created {Color.GREEN}{len(chunks)}{Color.RESET} chunks"
    )
    return state
