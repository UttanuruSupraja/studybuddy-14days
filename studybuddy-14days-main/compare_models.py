import os
import time
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env", override=True)
API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY is missing in .env")

models = {
    "Groq Large - GPT-OSS 120B": ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=API_KEY,
        temperature=0.3
    ),
    "Groq Small - GPT-OSS 20B": ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=API_KEY,
        temperature=0.3
    ),
    "Ollama - Llama 3.2 1B": ChatOllama(
        model="llama3.2:1b",
        temperature=0.3
    )
}

prompts = [
    "Explain artificial intelligence in simple English with two examples.",

    "Write a Python program to find the largest number in a list. "
    "Explain the code line by line.",

    "A student studies 2 hours every day for 7 days. "
    "How many total hours does the student study? "
    "Explain the calculation step by step."
]

results = {}

for model_name, llm in models.items():

    print("\n" + "=" * 65)
    print("MODEL:", model_name)
    print("=" * 65)

    # Warm up the model; do not include this in measurements
    print("Warming up model...")
    llm.invoke("Reply with READY only.")

    results[model_name] = []

    for index, prompt in enumerate(prompts, start=1):

        print(f"\nPROMPT {index}:")
        print(prompt)

        start_time = time.perf_counter()

        response = llm.invoke(prompt)

        end_time = time.perf_counter()

        elapsed = end_time - start_time
        answer = str(response.content)

        results[model_name].append({
            "time": elapsed,
            "answer": answer
        })

        print("\nANSWER:")
        print(answer)

        print(f"\nRESPONSE TIME: {elapsed:.2f} seconds")

print("\n\nEXPERIMENT COMPLETED")
print("=" * 65)

for model_name, entries in results.items():

    average = sum(x["time"] for x in entries) / len(entries)

    print(f"{model_name}:")
    for i, entry in enumerate(entries, start=1):
        print(f"  Prompt {i}: {entry['time']:.2f} seconds")

    print(f"  Average: {average:.2f} seconds")
