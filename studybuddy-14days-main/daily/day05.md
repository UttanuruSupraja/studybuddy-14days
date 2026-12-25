# Day 05 - Create Flashcards and Quiz Models

## Objective
Build structured flashcards and multiple-choice quizzes using LangChain and Pydantic.

## 1. Flashcard Model
- Created `Flashcard` and `FlashcardSet` models.
- Generated five flashcards for a given topic.
- Each flashcard contains a question and answer.

## 2. Quiz Model
- Created `QuizQuestion` and `QuizSet` models.
- Generated three multiple-choice questions.
- Each question contains four options.
- Validated the correct answer index between 0 and 3.

## 3. Terminal Quiz
- Created `day05_quiz.py`.
- Displayed generated flashcards.
- Asked the user to answer quiz questions.
- Checked answers and calculated the final score.

## 4. Files Created or Updated
- `studybuddy/schemas.py`
- `studybuddy/chains.py`
- `day05_quiz.py`
- `daily/day05.md`

## What I Learned
- How to create structured output using Pydantic.
- How to validate model-generated data.
- How to generate flashcards and quiz questions using LangChain.
- How to build an interactive terminal quiz and calculate scores.

## Result
Successfully generated flashcards and multiple-choice questions and tested the terminal quiz.
