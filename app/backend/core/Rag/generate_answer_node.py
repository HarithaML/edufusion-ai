# app/bakend/core/Rag/generate_answer_node.py
from langchain_classic.chains import RetrievalQA
from langchain_ollama import ChatOllama

from .types import RAGState


def generate_answer_node(state: RAGState) -> RAGState:
    """Generate answer using vectorstore + question"""

    question = state.get("question")
    vectorstore = state.get("vectorstore")

    # If no question or no vectorstore, return empty result
    if not question or not vectorstore:
        state["answer"] = None
        state["sources"] = []
        return state

    try:
        retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

        llm = ChatOllama(model="llama3", temperature=0.0)

        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=retriever,
            chain_type="stuff",
            return_source_documents=True,
            verbose=False,
        )

        result = qa_chain.invoke({"query": question})

        answer = result.get("result", None)
        sources = [
            doc.metadata.get("source", "unknown")
            for doc in result.get("source_documents", [])
        ]

        state["answer"] = answer
        state["sources"] = sources

    except Exception:
        state["answer"] = None
        state["sources"] = []

    return state
