from dotenv import load_dotenv
import os
import tempfile
from pathlib import Path
from langchain_community.document_loaders import TextLoader,WebBaseLoader,DirectoryLoader,PyPDFLoader

load_dotenv()

def load_text_file():
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as temp_file:
        temp_file.write(b"This is a sample text file for testing.")
        temp_file_path = Path(temp_file.name)
    try:
        loader = TextLoader(str(temp_file_path))
        documents = loader.load()

        for doc in documents:
            print(f"Loaded document content: {doc.page_content}")
    finally:
        os.remove(temp_file_path)

def pdf_loader(pdf_path: str):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    for i,doc in enumerate(documents):
        print(f"page {i} : {doc.page_content}")
        print(f"metadata : {doc.metadata}")
        print("-"*100)

pdf_loader("/home/subash/Documents/personal/learn/RAG/docs/langchain_demo.pdf")


# load_text_file()