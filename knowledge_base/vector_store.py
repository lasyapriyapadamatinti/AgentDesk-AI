import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

from knowledge_base.loader import load_and_split_documents

load_dotenv()


def create_vector_store():

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=os.getenv("GEMINI_API_KEY")
    )

    vector_store = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    if vector_store._collection.count() == 0:

        documents = load_and_split_documents()

        vector_store.add_documents(documents)

    return vector_store