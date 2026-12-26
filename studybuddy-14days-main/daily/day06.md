
# Day 06 - Chatbot with Memory

## Objective
Build a terminal-based chatbot using LangChain
and conversation history.

## 1. Chat Function
Created chat.py inside the studybuddy package.

Implemented:
- chat(history, user_text)
- System message
- Human messages
- AI messages
- Updated conversation history

## 2. StudyBuddy Persona
Created a friendly AI study assistant that:
- Encourages learners.
- Explains topics in simple language.
- Asks a check-your-understanding question
  at the end of explanations.

## 3. Memory Experiment

### Before Trimming
- Told StudyBuddy my name and exam date.
- Continued chatting about unrelated topics.
- Asked it to recall my name and exam date.
- It remembered the information because the
  conversation history was included.

### After Trimming
- Kept the system message and last four messages.
- Removed older conversation messages.
- Asked StudyBuddy to recall my details again.
- It could no longer reliably remember information
  that had been removed from the history.

## 4. History Trimming
Implemented trim_history().

Rule:
System message + last four conversation messages.

## 5. What I Learned
- How conversation history works in LangChain.
- Difference between user messages and AI messages.
- How system messages define chatbot behaviour.
- Why LLMs need conversation history in every request.
- How trimming history affects memory.
- How to build a terminal-based chatbot.

## Conclusion
Successfully built a StudyBuddy chatbot with
conversation history and tested memory before
and after trimming.
