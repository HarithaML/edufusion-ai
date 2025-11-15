# app/backend/core/Rag/rag_pipeline.py


def run_rag_pipeline(file_path: str, question: str):
    from langgraph.graph import StateGraph

    from .chunker_node import chunker
    from .embedder_node import embedder_node
    from .generate_answer_node import generate_answer_node
    from .load_pdf_node import load_pdf_node
    from .types import RAGState

    graph = StateGraph(RAGState)
    graph.add_node("load_pdf", load_pdf_node)
    graph.add_node("chunker", chunker)
    graph.add_node("embedder", embedder_node)
    graph.add_node("generate_answer", generate_answer_node)

    graph.set_entry_point("load_pdf")
    graph.add_edge("load_pdf", "chunker")
    graph.add_edge("chunker", "embedder")
    graph.add_edge("embedder", "generate_answer")
    graph.set_finish_point("generate_answer")

    app_pipeline = graph.compile()

    initial_state: RAGState = {
        "file_path": file_path,
        "question": question,
    }
    final_state = app_pipeline.invoke(initial_state)

    return {
        "answer": final_state.get("answer"),
        "sources": final_state.get("sources", []),
    }
