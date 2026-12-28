
# Day 08 – Document Loading and Summarisation

## Objective
The objective of Day 08 was to load study materials from different sources and generate meaningful summaries using an LLM.

## 1. Document Loading

I used the following study materials:

- Document1_Introduction_to_AI.pdf
- Document2_Machine_Learning_Basics.pdf
- Document3_Large_Language_Models.pdf
- study_notes.txt

I implemented `load_all()` in `studybuddy/loaders.py` using PyPDFLoader and TextLoader.

### Loading Results
- PDF files: 3
- PDF pages: 4
- Text files: 1
- Total loaded documents/pages: 5

## 2. Web Summarisation – Stuff Method

I used WebBaseLoader to load a Wikipedia page about Large Language Models.

The Stuff method passes the available text to the LLM in a single summarisation request.

Result: Successfully generated a summary of the web page.

## 3. PDF Summarisation – Map-Reduce Method

I loaded the PDF pages from the data folder.

The Map-Reduce approach:
1. Summarised each page separately.
2. Combined the individual summaries.
3. Generated a final summary from the combined content.

Result: Successfully generated a combined summary covering the main concepts.

## 4. Stuff vs Map-Reduce

| Stuff Method | Map-Reduce Method |
|---|---|
| Processes text in one request | Processes smaller sections separately |
| Faster for short documents | Takes more time because of multiple requests |
| Suitable for shorter content | Suitable for longer documents |
| Simple summarisation process | Combines summaries from multiple sections |

### Observation
The Stuff method was faster in my web-page experiment. Map-Reduce was more suitable for processing multiple PDF pages and combining their information.

## 5. StudyBuddy Application Update

Added a new feature called **Summarise My Notes**.

The feature:
- Loads PDF and TXT files from the data folder.
- Extracts readable text.
- Sends the content to the summarisation chain.
- Displays the generated summary in Streamlit.

## 6. Files Created or Updated

- studybuddy/loaders.py
- studybuddy/chains.py
- app.py
- day08_test.py
- daily/day08.md

## Conclusion

Day 08 helped me understand document loading, metadata extraction, and different summarisation techniques. I successfully integrated document summarisation into my StudyBuddy AI Learning Assistant.
