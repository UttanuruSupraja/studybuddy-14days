
from studybuddy.llm import get_llm
from langchain_core.messages import SystemMessage, HumanMessage

question = "Explain Artificial Intelligence to a beginner."

prompts = {
    "Patient Teacher": "You are a patient teacher. Explain AI in simple English with easy examples.",
    "Strict Examiner": "You are a strict examiner. Explain AI formally and precisely.",
    "Cricket Friend": "You are a friendly cricket fan. Explain AI using funny cricket examples."
}

for name, prompt in prompts.items():
    print("\n==========", name, "==========")

    llm = get_llm(temperature=0.7)

    response = llm.invoke([
        SystemMessage(content=prompt),
        HumanMessage(content=question)
    ])

    print(response.content)

print("\n========== TEMPERATURE COMPARISON ==========")

for temperature in [0, 1]:
    print("\nTemperature:", temperature)

    llm = get_llm(temperature=temperature)

    response = llm.invoke([
        SystemMessage(content=prompts["Cricket Friend"]),
        HumanMessage(content=question)
    ])

    print(response.content)
