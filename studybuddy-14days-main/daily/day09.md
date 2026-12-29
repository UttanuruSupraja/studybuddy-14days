
# Day 09 – Document Chunking and Embeddings

## 🎯 Objective

Understand document chunking, experiment with different chunk sizes, generate text embeddings and calculate cosine similarity between related and unrelated sentences.

## 1. Document Chunking Experiment

I loaded 5 documents from my data folder and experimented with three different chunk sizes: 300, 1000 and 2000 characters.

### Experimental Results

| Chunk Size | Number of Chunks | Chunks Not Ending with Sentence Punctuation |
|---|---:|---:|
| 300 | 34 | 22 |
| 1000 | 10 | 6 |
| 2000 | 7 | 3 |

### Observations

- **300 characters:** Generated 34 chunks. Many chunks did not end with sentence punctuation, indicating that sentence boundaries were frequently interrupted.
- **1000 characters:** Generated 10 chunks. It provided a balance between the number of chunks and the amount of context retained.
- **2000 characters:** Generated only 7 chunks. It produced fewer incomplete-looking chunk endings but created larger text segments.

Smaller chunk sizes generated more chunks, whereas larger chunk sizes generated fewer chunks.

## 2. Embeddings Experiment

I used the HuggingFace embedding model:

`sentence-transformers/all-MiniLM-L6-v2`

I generated embeddings for six sentences:
- Three sentences related to Artificial Intelligence.
- Three sentences about unrelated topics.

The model converted each sentence into a numerical vector.

## 3. Cosine Similarity Results

I calculated cosine similarity for all 15 possible sentence pairs.

| Sentence Pair | Cosine Similarity |
|---|---:|
| AI – Machine Learning | 0.6050 |
| AI – Deep Learning | 0.4840 |
| AI – Cricket | 0.1668 |
| AI – Gardening | 0.0863 |
| AI – Earth | 0.1226 |
| Machine Learning – Deep Learning | 0.4974 |
| Machine Learning – Cricket | 0.1430 |
| Machine Learning – Gardening | 0.1645 |
| Machine Learning – Earth | 0.1303 |
| Deep Learning – Cricket | 0.0031 |
| Deep Learning – Gardening | 0.1428 |
| Deep Learning – Earth | 0.0400 |
| Cricket – Gardening | 0.2106 |
| Cricket – Earth | 0.1088 |
| Gardening – Earth | 0.2427 |

## 4. Surprising Observation

The most surprising result was the similarity between:

- Cricket: "Cricket is a popular sport played with a bat and ball."
- Gardening: "Gardening involves growing plants, flowers and vegetables."

Their cosine similarity was **0.2106**.

Another unexpected result was that Gardening and Earth received a similarity score of **0.2427**, which was higher than some AI-related and unrelated sentence pairs.

This helped me understand that embeddings measure semantic similarity rather than simply classifying sentences into related and unrelated categories.

## 5. Final Chunk Size Selection

I selected **1000 characters with 100 characters of overlap** as my preferred starting configuration.

### Reason

- 300 characters generated too many small chunks.
- 1000 characters provided a reasonable balance between context and chunk count.
- 2000 characters generated fewer chunks but may contain more information than needed for focused retrieval.

The 1000-character configuration is my chosen starting point for StudyBuddy.

## 6. Technologies Used

- Python
- LangChain
- HuggingFace
- Sentence Transformers
- NumPy
- Cosine Similarity

## 7. Key Learnings

1. Learned how to split documents into smaller chunks.
2. Compared chunk sizes and their effects on document splitting.
3. Understood the importance of chunk overlap.
4. Learned how text embeddings convert sentences into numerical vectors.
5. Calculated cosine similarity between sentence embeddings.
6. Understood how semantic similarity supports information retrieval.

## 8. Conclusion

Day 9 helped me understand two important building blocks of Retrieval-Augmented Generation (RAG): document chunking and embeddings.

These concepts will help StudyBuddy retrieve relevant information from uploaded documents and provide more meaningful answers to students.

**Project:** StudyBuddy – AI-Powered Study Assistant

**Day:** 09/14