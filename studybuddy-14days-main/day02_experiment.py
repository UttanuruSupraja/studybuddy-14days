
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1
)

question = "Explain what an LLM is in exactly 3 short lines."

system_messages = [
    "You are a patient teacher. Explain everything in simple English.",
    "You are a strict examiner. Explain accurately using formal language.",
    "You are my friend. Explain everything using cricket examples."
]

for message in system_messages:
    print("\nSYSTEM MESSAGE:", message)

    reply = llm.invoke([
        ("system", message),
        ("human", question)
    ])

    print("AI RESPONSE:", reply.content)