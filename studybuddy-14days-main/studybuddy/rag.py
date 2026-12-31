
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
CHROMA_DIR = BASE_DIR / "chroma_db"

# Load the documents and create the vector database
def get_vectorstore():
    embeddings = get_embeddings()

    vectorstore = Chroma(
        collection_name="studybuddy",
        persist_directory=str(CHROMA_DIR),
        embedding_function=embeddings
    )

    # Add documents only if the database is empty
    if vectorstore._collection.count() == 0:
        docs = load_all(str(BASE_DIR / "data"))
        chunks = split_docs(docs)

        if not chunks:
            raise ValueError("No documents found in the data folder.")

        vectorstore.add_documents(chunks)
        print("Documents added to ChromaDB!")

    return vectorstore


# Initialize retriever
vectorstore = get_vectorstore()
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})


# Groq language model
llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0
)


# RAG prompt
prompt = ChatPromptTemplate.from_template("""
You are StudyBuddy, a helpful study assistant.

Answer the question using ONLY the information in the context below.

Rules:
1. Do not use outside knowledge.
2. If the context does not contain the answer, respond exactly:
   I don't know.
3. Give a simple and clear answer.
4. Never invent facts, sources or page numbers.

Context:
{context}

Question:
{question}

Answer:
""")


def answer_question(inputs):
    question = inputs["question"]

    # Retrieve relevant documents
    documents = retriever.invoke(question)

    # Prepare context
    context = "\n\n".join(
        doc.page_content for doc in documents
    )

    # Generate answer
    response = (prompt | llm).invoke({
        "context": context,
        "question": question
    })

    answer = response.content

    # Prepare source information
    sources = []

    for doc in documents:
        source = doc.metadata.get("source", "Unknown source")

        page = doc.metadata.get("page_label")

        if page is None:
            page_number = doc.metadata.get("page")
            if page_number is not None:
                page = str(int(page_number) + 1)
            else:
                page = "Unknown"

        sources.append({
            "source": Path(source).name,
            "page": page,
            "content": doc.page_content[:250]
        })

    return {
        "answer": answer,
        "sources": sources
    }


# Final RAG chain
rag_chain = RunnableLambda(answer_question)
