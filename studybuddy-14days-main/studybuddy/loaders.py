
from pathlib import Path
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)

def load_all(folder):
    documents = []
    folder = Path(folder)

    for file in folder.rglob("*"):
        if file.suffix.lower() == ".pdf":
            documents.extend(
                PyPDFLoader(str(file)).load()
            )

        elif file.suffix.lower() == ".txt":
            documents.extend(
                TextLoader(
                    str(file),
                    encoding="utf-8"
                ).load()
            )

    return documents