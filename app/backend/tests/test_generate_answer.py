from ..core.Rag.chunker_node import chunker
from ..core.Rag.embedder_node import embedder_node
from ..core.Rag.generate_answer_node import generate_answer_node
from ..core.Rag.load_pdf_node import load_pdf_node
from ..core.Rag.types import RAGState
from ..utils.sample_pdf_generator import create_sample_pdf


def test_generate_answer_node():
    # Build state until vectorstore
    pdf_path = create_sample_pdf()
    state: RAGState = {}
    state = load_pdf_node({"file_path": str(pdf_path)})
    state = chunker(state)
    state = embedder_node(state)

    # Add a question
    state["question"] = "What is this document about?"

    # Act
    new_state = generate_answer_node(state)

    # Assert
    assert "answer" in new_state
    assert isinstance(new_state["answer"], str)
    assert len(new_state["answer"]) > 0
