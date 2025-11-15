# app/backend/core/essay_grading_system/types.py
from typing import Any, List, TypedDict


class EssayGradingState(TypedDict, total=False):
    file_path: str  # Path to uploaded essay
    essay_text: str  # Full text of essay
    chunks: List[Any]  # Chunked essay
    vectorstore: Any  # Embeddings storage
    rubric: dict  # Rubric definition
    evaluation: dict  # LLM output: scores + feedback
