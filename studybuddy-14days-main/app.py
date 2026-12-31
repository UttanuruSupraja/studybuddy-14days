

import streamlit as st

from studybuddy.chat import chat, trim_history
from studybuddy.rag import rag_chain
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_chain
)
from studybuddy.loaders import load_all


# Page configuration
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy")
st.caption("Your AI-powered personal study assistant | v0.2")


# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "show_explanation" not in st.session_state:
    st.session_state.show_explanation = False

if "show_flashcards" not in st.session_state:
    st.session_state.show_flashcards = False

if "show_summary" not in st.session_state:
    st.session_state.show_summary = False

if "show_rag_answer" not in st.session_state:
    st.session_state.show_rag_answer = False

if "rag_answer" not in st.session_state:
    st.session_state.rag_answer = None

if "rag_sources" not in st.session_state:
    st.session_state.rag_sources = []


# Sidebar
st.sidebar.title("📖 Study Tools")

topic = st.sidebar.text_input(
    "Enter a topic",
    placeholder="e.g. Machine Learning"
)

level = st.sidebar.selectbox(
    "Learning Level",
    ["Beginner", "Intermediate", "Advanced"]
)


# Explain button
if st.sidebar.button("Explain", use_container_width=True):
    if topic.strip():
        try:
            with st.spinner("Preparing your explanation..."):
                result = study_chain.invoke({
                    "topic": topic,
                    "level": level
                })

            st.session_state.explanation = result["explanation"]
            st.session_state.revision_points = result["revision_points"]
            st.session_state.show_explanation = True

        except Exception as e:
            st.error(f"Explanation error: {e}")
    else:
        st.sidebar.warning("Please enter a topic.")


# Flashcards button
if st.sidebar.button("Flashcards", use_container_width=True):
    if topic.strip():
        try:
            with st.spinner("Creating flashcards..."):
                result = make_flashcards(topic)

            st.session_state.flashcards = result.flashcards
            st.session_state.show_flashcards = True

        except Exception as e:
            st.error(f"Flashcard error: {e}")
    else:
        st.sidebar.warning("Please enter a topic.")


# Summarise Notes button
if st.sidebar.button(
    "📄 Summarise my notes",
    use_container_width=True
):
    try:
        with st.spinner("Loading your study materials..."):

            documents = load_all("data")

            valid_documents = [
                doc for doc in documents
                if doc.page_content.strip()
            ]

            if not valid_documents:
                st.warning(
                    "No readable PDF or text documents found in data folder."
                )

            else:
                text = "\n\n".join(
                    doc.page_content for doc in valid_documents
                )

                with st.spinner("StudyBuddy is summarising..."):
                    summary = summarise_chain.invoke({
                        "text": text[:12000]
                    })

                st.session_state.notes_summary = summary
                st.session_state.show_summary = True

    except Exception as e:
        st.error(f"Summarisation error: {e}")


# Display notes summary
if st.session_state.show_summary:
    st.divider()
    st.subheader("📄 Your Notes Summary")
    st.markdown(st.session_state.notes_summary)


# Display explanation
if st.session_state.show_explanation:
    st.subheader("📝 Topic Explanation")
    st.write(st.session_state.explanation)

    st.subheader("🔑 Revision Points")
    st.write(st.session_state.revision_points)


# Display flashcards
if st.session_state.show_flashcards:
    st.subheader("🗂️ Generated Flashcards")

    for index, card in enumerate(
        st.session_state.flashcards, start=1
    ):
        with st.expander(f"Flashcard {index}"):
            st.markdown(f"**Question:** {card.question}")
            st.markdown(f"**Answer:** {card.answer}")


# ==========================================
# ASK MY NOTES - DAY 11 FEATURE
# ==========================================

st.divider()
st.header("📚 Ask my notes")

st.write(
    "Ask questions from your uploaded study materials. "
    "StudyBuddy will search your notes and provide an answer with sources."
)

with st.form("ask_notes_form"):

    notes_question = st.text_input(
        "Enter your question",
        placeholder="What is Artificial Intelligence?"
    )

    ask_button = st.form_submit_button(
        "🔍 Get Answer",
        use_container_width=True
    )

    if ask_button:

        if notes_question.strip():

            try:
                with st.spinner("Searching your notes..."):

                    result = rag_chain.invoke({
                        "question": notes_question
                    })

                st.session_state.rag_answer = result["answer"]
                st.session_state.rag_sources = result["sources"]
                st.session_state.show_rag_answer = True

            except Exception as e:

                st.session_state.show_rag_answer = False
                st.error(f"RAG error: {e}")

        else:

            st.warning("Please enter a question.")


# Display RAG answer
if st.session_state.show_rag_answer:

    st.subheader("💡 StudyBuddy's Answer")

    st.write(st.session_state.rag_answer)

    with st.expander("📖 View Sources and Page Numbers"):

        if st.session_state.rag_sources:

            for index, source in enumerate(
                st.session_state.rag_sources,
                start=1
            ):

                st.markdown(f"**Source {index}**")

                st.write(
                    f"File: {source['source']}"
                )

                st.write(
                    f"Page: {source['page']}"
                )

                st.caption(source["content"])

                st.divider()

        else:

            st.info("No source documents were retrieved.")


# ==========================================
# CHAT WITH STUDYBUDDY
# ==========================================

st.divider()
st.subheader("💬 Chat with StudyBuddy")


# Display conversation
for message in st.session_state.chat_history:

    if message.type == "human":

        with st.chat_message("user"):
            st.write(message.content)

    elif message.type == "ai":

        with st.chat_message("assistant"):
            st.write(message.content)


# Chat input
user_input = st.chat_input(
    "Ask me anything about your studies..."
)

if user_input:

    with st.chat_message("user"):
        st.write(user_input)

    try:

        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                response, updated_history = chat(
                    st.session_state.chat_history,
                    user_input
                )

                st.session_state.chat_history = trim_history(
                    updated_history
                )

                st.write(response)

    except Exception as e:

        st.error(f"Chat error: {e}")
