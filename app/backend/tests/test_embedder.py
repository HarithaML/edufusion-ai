from ..core.Rag.chunker_node import chunker
from ..core.Rag.embedder_node import embedder_node
from ..core.Rag.load_pdf_node import load_pdf_node
from ..core.Rag.types import RAGState
from ..utils.sample_pdf_generator import create_sample_pdf


def test_embedder_node():
    # Build pipeline until chunks
    pdf_path = create_sample_pdf()
    state: RAGState = {}
    state = load_pdf_node({"file_path": str(pdf_path)})
    state = chunker(state)

    # Act
    new_state = embedder_node(state)

    # Assert
    assert "vectorstore" in new_state
    assert new_state["vectorstore"] is not None
