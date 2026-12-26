
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from studybuddy.llm import get_llm


# StudyBuddy personality
SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly AI study assistant. "
        "Be supportive and encourage learners. "
        "Explain concepts in simple language. "
        "At the end of every explanation, ask one "
        "check-your-understanding question. "
        "Remember information from the conversation history."
    )
)


def chat(history, user_text):
    """
    Send a user message and return the AI reply
    along with the updated conversation history.
    """

    messages = list(history)

    # Add system message if it is missing
    if not messages or not isinstance(messages[0], SystemMessage):
        messages.insert(0, SYSTEM_MESSAGE)

    # Add the new user message
    messages.append(HumanMessage(content=user_text))

    # Get AI response
    llm = get_llm()
    response = llm.invoke(messages)

    # Update conversation history
    messages.append(AIMessage(content=response.content))

    return response.content, messages


def trim_history(history):
    """
    Keep the system message and only the last
    four conversation messages.
    """

    if not history:
        return [SYSTEM_MESSAGE]

    system_message = next(
        (msg for msg in history if isinstance(msg, SystemMessage)),
        SYSTEM_MESSAGE
    )

    other_messages = [
        msg for msg in history
        if not isinstance(msg, SystemMessage)
    ]

    return [system_message] + other_messages[-4:]


if __name__ == "__main__":

    history = [SYSTEM_MESSAGE]

    print("\n===== STUDYBUDDY CHAT =====")
    print("Type 'trim' to shorten history.")
    print("Type 'exit' to quit.\n")

    while True:

        user_text = input("You: ").strip()

        if user_text.lower() == "exit":
            print("StudyBuddy: Happy learning! Goodbye!")
            break

        if user_text.lower() == "trim":
            history = trim_history(history)
            print("\nHistory trimmed successfully!")
            print("System message + last four messages retained.\n")
            continue

        if not user_text:
            continue

        try:
            reply, history = chat(history, user_text)
            print("\nStudyBuddy:", reply, "\n")

        except Exception as error:
            print("\nError:", error)
            print("Please check your Groq API configuration.\n")
