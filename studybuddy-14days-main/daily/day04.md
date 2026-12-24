# Day 04 - Build Study Chains

## Objective
Build two LangChain workflows to explain topics according to the student's learning level and generate important revision points.

## 1. Explain Chain
Created `explain_chain` using `ChatPromptTemplate`, LLM, and `StrOutputParser`.

It explains a given topic based on the selected learning level: school, college, or professional.

## 2. Study Chain
Created `study_chain` as a two-step workflow.

- Step 1: Generate an explanation of the given topic.
- Step 2: Convert the explanation into exactly three important revision points.

Used `RunnablePassthrough` and `.assign()` to pass data between the steps.

## 3. Batch Execution
Tested the chains using three Computer Science topics:

1. NumPy
2. Machine Learning
3. Decision Tree

Used the `.batch()` method to process multiple topics.

## 4. Workflow vs Agent
A workflow follows predefined steps to complete a task, whereas an agent can decide which actions and tools to use based on the situation.

## 5. Technologies Used
- Python
- LangChain
- Groq LLM
- ChatPromptTemplate
- StrOutputParser
- RunnablePassthrough
- Batch Processing

## 6. What I Learned
- How to create and connect multiple LangChain components.
- How to use prompt templates to guide LLM responses.
- How to generate explanations based on different learning levels.
- How `RunnablePassthrough` and `.assign()` pass data between workflow steps.
- The difference between `.invoke()` and `.batch()`.
- How to process multiple topics using batch execution.
- The difference between a predefined workflow and an AI agent.

## Learning Outcome
Successfully learned how to build a two-step AI workflow using LangChain, generate topic explanations, and convert them into revision points. This helped me understand how AI workflows can make studying and exam preparation easier.

**Day 04 completed – Building StudyBuddy one step at a time!**
