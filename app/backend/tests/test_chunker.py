from ..core.Rag.chunker_node import chunker
from ..core.Rag.load_pdf_node import load_pdf_node
from ..core.Rag.types import RAGState
from ..utils.sample_pdf_generator import create_sample_pdf


def test_chunker_node():
    # Load PDF first
    pdf_path = create_sample_pdf()
    state: RAGState = load_pdf_node({"file_path": str(pdf_path)})

    # Act
    new_state = chunker(state)

    # Assert
    assert "chunks" in new_state, "Chunker must save chunks to state"
    assert len(new_state["chunks"]) > 0, "Chunker should output chunks"
