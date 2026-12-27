
import streamlit as st

from studybuddy.chat import chat, trim_history
from studybuddy.chains import study_chain, make_flashcards

# Page configuration
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy")
st.caption("Your AI-powered personal study assistant")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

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

# Display explanation
if st.session_state.get("show_explanation", False):
    st.subheader("📝 Topic Explanation")
    st.write(st.session_state.explanation)

    st.subheader("🔑 Revision Points")
    st.write(st.session_state.revision_points)

# Display flashcards
if st.session_state.get("show_flashcards", False):
    st.subheader("🗂️ Generated Flashcards")

    for index, card in enumerate(
        st.session_state.flashcards, start=1
    ):
        with st.expander(f"Flashcard {index}"):
            st.markdown(f"**Question:** {card.question}")
            st.markdown(f"**Answer:** {card.answer}")

# Chat section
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
user_input = st.chat_input("Ask me anything about your studies...")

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
