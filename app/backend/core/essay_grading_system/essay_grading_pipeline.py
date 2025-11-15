def run_essay_grading_pipeline(file_path: str, rubric: dict = None):
    from langgraph.graph import StateGraph

    from .chunk_essay_node import chunk_essay_node
    from .embed_essay_node import embed_essay_node
    from .generate_evaluation_node import generate_evaluation_node
    from .load_essay_node import load_essay_node
    from .types import EssayGradingState

    if rubric is None:
        rubric = {
            "Grammar": "Score 1-10",
            "Clarity": "Score 1-10",
            "Structure": "Score 1-10",
            "Originality": "Score 1-10",
            "Evidence": "Score 1-10",
        }

    graph = StateGraph(EssayGradingState)
    graph.add_node("load_essay", load_essay_node)
    graph.add_node("chunk_essay", chunk_essay_node)
    graph.add_node("embed_essay", embed_essay_node)
    graph.add_node("evaluate_essay", generate_evaluation_node)

    graph.set_entry_point("load_essay")
    graph.add_edge("load_essay", "chunk_essay")
    graph.add_edge("chunk_essay", "embed_essay")
    graph.add_edge("embed_essay", "evaluate_essay")
    graph.set_finish_point("evaluate_essay")

    app_pipeline = graph.compile()

    initial_state: EssayGradingState = {
        "file_path": file_path,
        "rubric": rubric,
    }

    final_state = app_pipeline.invoke(initial_state)
    evaluation = final_state.get("evaluation", {})
    return evaluation
