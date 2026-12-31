
# Day 11/14 - Retrieval-Augmented Generation (RAG)

## Objective
Built a Retrieval-Augmented Generation (RAG) chain
and connected it to the StudyBuddy Streamlit application.

## What I implemented

1. Created studybuddy/rag.py.
2. Connected ChromaDB with the RAG chain.
3. Retrieved relevant document chunks.
4. Used Groq to generate answers from retrieved context.
5. Added source filenames and page numbers.
6. Added an Ask my notes mode to the Streamlit app.
7. Added a source expander to display references.

## Testing

Tested five questions that my notes answer:

1. What is Artificial Intelligence?
2. What is Machine Learning?
3. What is Deep Learning?
4. What are the applications of AI?
5. How do Large Language Models process text?

Tested two questions outside my notes:

1. What is the capital of Mars?
2. Who won the 2026 FIFA World Cup?

## Important learning

RAG combines document retrieval with language generation.

It helps an AI application answer questions using
specific documents instead of relying only on its
general knowledge.

## Project milestone

StudyBuddy v0.2

Added the Ask my notes feature with source references.
