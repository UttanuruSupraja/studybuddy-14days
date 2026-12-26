

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from studybuddy.llm import get_llm


# StudyBuddy personality
SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly AI study assistant. "
        "Be supportive and encourage learners. "
        "Explain concepts in simple language. "
        "At the end of every explanation, ask one "
        "check-your-understanding question."
    )
)


def chat(history, user_text):
    """Send a message and return the reply and updated history."""

    messages = list(history)

    # Ensure system message is present
    if not messages or not isinstance(messages[0], SystemMessage):
        messages.insert(0, SYSTEM_MESSAGE)

    # Add user message
    messages.append(HumanMessage(content=user_text))

    # Get response from Groq
    llm = get_llm()
    response = llm.invoke(messages)

    # Add AI response
    messages.append(AIMessage(content=response.content))

    return response.content, messages


def trim_history(history):
    """Keep system message and last four messages."""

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

        # Exit chatbot
        if user_text.lower() == "exit":
            print("StudyBuddy: Happy learning! Goodbye!")
            break

        # Trim conversation history
        elif user_text.lower() == "trim":

            history = trim_history(history)

            print("\nHistory trimmed successfully!")
            print("System message + last four messages retained.")

            print("\nRemaining conversation:")

            for message in history:
                print(
                    type(message).__name__,
                    ":",
                    message.content
                )

            print("\nChat continues!\n")
            continue

        # Ignore empty input
        elif not user_text:
            continue

        # Normal conversation
        else:
            try:
                reply, history = chat(history, user_text)

                print("\nStudyBuddy:", reply, "\n")

            except Exception as error:
                print("\nError:", error)
                print("Please check your Groq API configuration.\n")
