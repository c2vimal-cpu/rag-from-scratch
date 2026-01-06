import os
from langchain_community.document_loaders import TextLoader

def load_documents(data_dir: str):
    documents = []

    for filename in os.listdir(data_dir):
        if filename.endswith(".txt"):
            path = os.path.join(data_dir, filename)
            loader = TextLoader(path, encoding="utf-8")
            docs = loader.load()

            for doc in docs:
                doc.metadata["source"] = filename

            documents.extend(docs)

    return documents
