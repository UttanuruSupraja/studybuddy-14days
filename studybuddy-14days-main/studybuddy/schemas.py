
from pydantic import BaseModel, Field
from typing import List


class Flashcard(BaseModel):
    question: str
    answer: str


class FlashcardSet(BaseModel):
    flashcards: List[Flashcard] = Field(
        description="Exactly five flashcards"
    )


class QuizQuestion(BaseModel):
    question: str
    options: List[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four answer options"
    )
    correct_option_index: int = Field(
        ge=0,
        le=3,
        description="Index of correct answer, from 0 to 3"
    )


class QuizSet(BaseModel):
    questions: List[QuizQuestion] = Field(
        min_length=3,
        max_length=3
    )
