
from langchain_community.document_loaders import WebBaseLoader
from studybuddy.chains import summarise_chain

# Load a web page about Large Language Models
url = "https://en.wikipedia.org/wiki/Large_language_model"

loader = WebBaseLoader(url)
web_docs = loader.load()

print("WEB DOCUMENTS:", len(web_docs))
print("WEB PAGE METADATA:", web_docs[0].metadata)

# Summarise using Stuff method
web_text = web_docs[0].page_content[:8000]

summary = summarise_chain.invoke({"text": web_text})

print("\n===== WEB PAGE SUMMARY (STUFF METHOD) =====")
print(summary)

from studybuddy.loaders import load_all

# Load PDF documents
pdf_docs = load_all("data")

# Remove empty pages
pdf_docs = [doc for doc in pdf_docs if doc.page_content.strip()]

print("\nTOTAL PDF PAGES:", len(pdf_docs))

# MAP: Summarise each PDF page separately
page_summaries = []

for i, page in enumerate(pdf_docs):
    print(f"\nSummarising PDF page {i + 1}...")

    summary = summarise_chain.invoke({
        "text": page.page_content
    })

    page_summaries.append(summary)

# REDUCE: Combine all page summaries
combined_summaries = "\n\n".join(page_summaries)

final_summary = summarise_chain.invoke({
    "text": combined_summaries
})

print("\n===== PDF SUMMARY (MAP-REDUCE METHOD) =====")
print(final_summary)
