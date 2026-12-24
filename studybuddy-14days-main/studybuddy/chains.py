from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm


# Step 1: Explain the topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful StudyBuddy teacher.
        Explain the given topic at the requested level.
        Use simple language, clear examples and proper structure.
        The level can be school, college or professional."""
    ),
    (
        "human",
        "Explain {topic} at {level} level."
    )
])


# Step 2: Convert explanation into revision points
revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a study revision assistant.
        Convert the given explanation into exactly
        three short, clear and important revision points."""
    ),
    (
        "human",
        """Topic: {topic}

        Explanation:
        {explanation}

        Give exactly three revision points."""
    )
])


# Initialize the language model
llm = get_llm(temperature=0.3)


# Individual explanation chain
explain_chain = explain_prompt | llm | StrOutputParser()


# Revision points chain
revision_chain = revision_prompt | llm | StrOutputParser()


# Two-step study workflow
study_chain = (
    RunnablePassthrough
    .assign(explanation=explain_chain)
    .assign(revision_points=revision_chain)
)
