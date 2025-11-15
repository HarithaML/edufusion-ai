from ..core.Rag.load_pdf_node import load_pdf_node
from ..core.Rag.types import RAGState
from ..utils.sample_pdf_generator import create_sample_pdf


def test_load_pdf_node():
    # Arrange — create sample PDF
    pdf_path = create_sample_pdf()
    initial_state: RAGState = {"file_path": str(pdf_path)}

    # Act
    new_state = load_pdf_node(initial_state)

    # Assert
    assert "documents" in new_state, "Node must store 'documents' in state"
    assert len(new_state["documents"]) > 0, "PDF should contain pages"
