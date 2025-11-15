# app/backend/core/generate_evaluation_node.py

import json

from langchain_classic.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from utils.logger import Color, logger

from .groq_llm import get_groq_llm
from .types import EssayGradingState


def generate_evaluation_node(state: EssayGradingState) -> EssayGradingState:
    essay_text = state.get("essay_text", "")
    rubric = state.get("rubric", {})

    if not essay_text:
        logger.warning("No essay text found for evaluation.")
        state["evaluation"] = {}
        return state

    try:
        logger.info(
            f"Evaluating essay of length "
            f"{Color.GREEN}{len(essay_text)}{Color.RESET} characters"
        )

        llm = get_groq_llm(temperature=0.0)

        prompt_template = PromptTemplate(
            input_variables=["essay_text", "rubric"],
            template="""
        You are an expert essay grader. Use the following rubric: {rubric}

        Return ONLY valid JSON:

        {{
          "scores": {{ "Criterion": number }},
          "feedback": "string"
        }}

        Essay:
        {essay_text}
        """,
        )

        chain = prompt_template | llm | StrOutputParser()

        # ---- RUN LLM ----
        result_text = chain.invoke({"essay_text": essay_text, "rubric": rubric})

        # ---- ENSURE VALID JSON ----
        try:
            evaluation = json.loads(result_text)
        except json.JSONDecodeError:
            logger.error(
                f"{Color.RED}Invalid JSON received from LLM. Raw output saved.{Color.RESET}"
            )
            evaluation = {"scores": {}, "feedback": ""}

        state["evaluation"] = evaluation

        feedback_text = evaluation.get("feedback", "")
        logger.info(
            f"Evaluation generated. Feedback length: "
            f"{Color.GREEN}{len(feedback_text)}{Color.RESET} characters"
        )

    except Exception as e:
        logger.error(
            f"Error during essay evaluation: {Color.RED}{e}{Color.RESET}",
            exc_info=True,
        )
        state["evaluation"] = {"scores": {}, "feedback": ""}

    return state
