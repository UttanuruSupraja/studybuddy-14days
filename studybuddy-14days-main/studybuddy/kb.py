

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


# Split documents into chunks
def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_documents(docs)


# Load embedding model
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# Build and persist Chroma index
def build_index(
    chunks,
    persist_directory="chroma_db"
):
    embeddings = get_embeddings()

    vectorstore = Chroma(
        collection_name="studybuddy",
        embedding_function=embeddings,
        persist_directory=persist_directory
    )

    # Add documents only if the database is empty
    if vectorstore._collection.count() == 0:
        vectorstore.add_documents(chunks)
        print("Documents added to ChromaDB!")
    else:
        print("ChromaDB already contains documents.")
        print("Skipping duplicate insertion.")

    print("Total stored chunks:",
          vectorstore._collection.count())

    return vectorstore


# Create retriever

def get_retriever(
    vectorstore,
    k=3,
    search_type="mmr"
):
    return vectorstore.as_retriever(
        search_type=search_type,
        search_kwargs={
            "k": k,
            "fetch_k": 11,
            "lambda_mult": 0.7
        } if search_type == "mmr" else {
            "k": k
        }
    )

