from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from studybuddy.schemas import FlashcardSet, QuizSet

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

# Day 05: Flashcard generation
flashcard_llm = get_llm(temperature=0.3).with_structured_output(
    FlashcardSet
)

def make_flashcards(topic):
    prompt = f"""
    Create exactly five useful study flashcards about {topic}.
    Each flashcard must have a clear question and a correct answer.
    """
    result = flashcard_llm.invoke(prompt)
    return result


# Day 05: Quiz generation
quiz_llm = get_llm(temperature=0.3).with_structured_output(
    QuizSet
)

def make_quiz(topic):
    prompt = f"""
    Create exactly three multiple-choice questions about {topic}.
    Each question must have exactly four options.
    Set correct_option_index to the zero-based index
    of the correct answer (0, 1, 2 or 3).
    """
    result = quiz_llm.invoke(prompt)

    # Validate correct answer indexes
    for question in result.questions:
        if not 0 <= question.correct_option_index <= 3:
            raise ValueError("Invalid correct option index")

    return result
# Day 08 - Summarisation Chain
summarise_prompt = ChatPromptTemplate.from_template(
    """
    You are StudyBuddy, an AI study assistant.

    Summarise the following study material
    for a beginner in simple English.

    Include:
    1. Main topic
    2. Important points
    3. Key concepts
    4. Short conclusion

    Study Material:
    {text}
    """
)

summarise_chain = (
    summarise_prompt
    | get_llm()
    | StrOutputParser()
)