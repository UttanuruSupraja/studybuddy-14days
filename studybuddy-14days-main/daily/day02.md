
# Day 2 – First LLM Application

## Objective
To connect Python with an LLM using LangChain and understand how system messages and temperature influence AI responses.

## 1. Environment Setup
- Created a Python virtual environment.
- Installed the required packages.
- Configured OpenAI API access using environment variables.

## 2. System Message Experiments

Question: Explain Artificial Intelligence to a beginner.

Tested the same question with three different system messages.

### Experiment 1: Patient Teacher
The AI explained Artificial Intelligence using simple English and beginner-friendly examples.

### Experiment 2: Strict Examiner
The AI provided a formal, precise and technically focused explanation.

### Experiment 3: Cricket Friend
The AI explained Artificial Intelligence using cricket examples and funny comparisons.

## 3. Temperature Experiment

Compared the Cricket Friend system message at two temperatures.

- Temperature 0: More consistent and predictable responses.
- Temperature 1: More varied and creative responses.

## 4. Project Development

Created `studybuddy/llm.py` with a reusable `get_llm()` function to initialize the chat model.

## 5. Learning Outcomes

- Understood how to connect Python with an LLM.
- Learned the importance of system messages.
- Explored how temperature influences response generation.
- Learned to organize reusable LLM code.

## Conclusion

Successfully explored different ways of interacting with an LLM and understood how system messages and temperature can change AI-generated responses.
