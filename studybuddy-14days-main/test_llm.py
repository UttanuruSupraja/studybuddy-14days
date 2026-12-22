

from studybuddy.llm import get_llm
from langchain_core.messages import SystemMessage, HumanMessage

print("Testing Groq LLM connection...")

llm = get_llm(temperature=0)

response = llm.invoke([
    SystemMessage(
        content="You are a helpful AI teacher."
    ),
    HumanMessage(
        content="Explain Artificial Intelligence in two simple sentences."
    )
])

print("\nLLM Response:")
print(response.content)

print("\nGroq LLM connection successful!")
