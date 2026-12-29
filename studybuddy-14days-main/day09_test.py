
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs

# Load your existing PDF documents
docs = load_all("data")

print("Total original documents:", len(docs))

# Test three chunk sizes
chunk_sizes = [300, 1000, 2000]

for size in chunk_sizes:

    chunks = split_docs(
        docs,
        chunk_size=size,
        chunk_overlap=100
    )

    print("\n-----------------------------")
    print("CHUNK SIZE:", size)
    print("TOTAL CHUNKS:", len(chunks))

    # Check whether chunks end with sentence punctuation
    incomplete = 0

    for chunk in chunks:
        text = chunk.page_content.strip()

        if text and text[-1] not in ".!?":
            incomplete += 1

    print("Chunks not ending with sentence punctuation:", incomplete)

    # Display first two chunks
    for i, chunk in enumerate(chunks[:2]):
        print(f"\nChunk {i + 1}:")
        print(chunk.page_content[:300])
