
# Day 10/14 – Vector Database & Retrieval

## Objective
Today I explored ChromaDB and semantic retrieval in my StudyBuddy project.

## 1. ChromaDB Implementation
- Stored 11 document chunks in ChromaDB.
- Used HuggingFace sentence-transformer embeddings.
- Implemented build_index() to avoid duplicate insertion.
- Implemented get_retriever().

## 2. Five Question Retrieval Test

| Question | Retrieved Source | Page | Correct |
|---|---|---|---|
| What is artificial intelligence? | Document1_Introduction_to_AI.pdf | 0 | Yes |
| What is a large language model? | Document3_Large_Language_Models.pdf | 0 | Yes |
| How do language models process text? | Document3_Large_Language_Models.pdf | 1 | Yes |
| What are the applications of AI? | Document1_Introduction_to_AI.pdf | 0 | Yes |
| What are the limitations of LLMs? | Document3_Large_Language_Models.pdf | 0 | Yes |

Note: PDF page numbers shown are zero-based metadata indices.

## 3. Retrieval Comparison

- k=2: Retrieved two passages.
- k=6: Retrieved six passages with additional context.
- Similarity: Retrieved passages based on semantic similarity.
- MMR: Retrieved relevant passages with more diversity.

## 4. Observation

All five questions returned relevant document passages.

ChromaDB successfully stored 11 chunks and supported persistent retrieval.

## 5. Learning

I learned how vector databases store embeddings and how
semantic search retrieves information based on meaning
and context rather than exact keyword matching.

## 6. Files
- studybuddy/kb.py
- daily/day10.md
- day10_test.py
- .gitignore
