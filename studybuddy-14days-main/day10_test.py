

from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, build_index, get_retriever

# 1. Load documents
docs = load_all("data")

# 2. Split documents
chunks = split_docs(docs)

print("Total chunks:", len(chunks))

# 3. Build Chroma index
db = build_index(chunks)

# Five questions
questions = [
    "What is artificial intelligence?",
    "What is a large language model?",
    "How do language models process text?",
    "What are the applications of AI?",
    "What are the limitations of large language models?"
]

# 4. Compare retrieval methods
for question in questions:

    print("\n" + "=" * 60)
    print("QUESTION:", question)

    # Similarity search k=2
    retriever_2 = get_retriever(
        db, k=2, search_type="similarity"
    )

    results_2 = retriever_2.invoke(question)

    print("\nSIMILARITY SEARCH (k=2)")

    for doc in results_2:
        print("Source:", doc.metadata.get("source", "Unknown"))
        print("Page:", doc.metadata.get("page", "Unknown"))
        print("Content:", doc.page_content[:250])
        print("-" * 40)

    # Similarity search k=6
    retriever_6 = get_retriever(
        db, k=6, search_type="similarity"
    )

    results_6 = retriever_6.invoke(question)

    print("\nSIMILARITY SEARCH (k=6)")

    for doc in results_6:
        print("Source:", doc.metadata.get("source", "Unknown"))
        print("Page:", doc.metadata.get("page", "Unknown"))
        print("Content:", doc.page_content[:250])
        print("-" * 40)

    # MMR search k=2
    mmr_retriever = get_retriever(
        db, k=2, search_type="mmr"
    )

    mmr_results = mmr_retriever.invoke(question)

    print("\nMMR SEARCH (k=2)")

    for doc in mmr_results:
        print("Source:", doc.metadata.get("source", "Unknown"))
        print("Page:", doc.metadata.get("page", "Unknown"))
        print("Content:", doc.page_content[:250])
        print("-" * 40)

print("\nDay 10 retrieval testing completed!")
