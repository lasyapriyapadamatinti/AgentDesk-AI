import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

from knowledge_base.loader import load_and_split_documents

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
CHROMA_PATH = BASE_DIR / "chroma_db"


def create_vector_store():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing from the environment.")

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=api_key
    )

    vector_store = Chroma(
        persist_directory=str(CHROMA_PATH),
        embedding_function=embeddings
    )

    collection_count = vector_store._collection.count()

    if collection_count == 0:

        documents = load_and_split_documents()

        if not documents:
            raise ValueError("No documents found in the knowledge base.")

        vector_store.add_documents(documents)

        print(f"Vector store initialized with {len(documents)} document chunks.")

    else:

        print(f"Existing vector store loaded with {collection_count} documents.")

    return vector_store