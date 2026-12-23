


import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_llm(temperature=0.3):
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing in .env")

        model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

        return ChatGroq(
            model=model,
            api_key=api_key,
            temperature=temperature
        )

    elif provider == "ollama":
        model = os.getenv("OLLAMA_MODEL", "llama3.2:1b")

        return ChatOllama(
            model=model,
            temperature=temperature
        )

    else:
        raise ValueError(
            "Invalid LLM_PROVIDER. Choose 'groq' or 'ollama'."
        )
