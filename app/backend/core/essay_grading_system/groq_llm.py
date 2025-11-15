# app/backend/core/essay_grading_system/groq_llm.py
from langchain_groq import ChatGroq
from pydantic import SecretStr
from utils.config import GROQ_API_KEY, GROQ_MODEL


def get_groq_llm(temperature=0.0):
    return ChatGroq(
        api_key=SecretStr(GROQ_API_KEY),
        model=GROQ_MODEL,
        temperature=temperature,
        stop_sequences=None,
    )
