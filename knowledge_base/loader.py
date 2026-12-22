from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


BASE_DIR = Path(__file__).resolve().parent.parent

POLICY_FILE = BASE_DIR / "knowledge_base" / "company_policies.txt"


def load_and_split_documents():

    if not POLICY_FILE.exists():
        raise FileNotFoundError(
            f"Company policy file not found: {POLICY_FILE}"
        )

    loader = TextLoader(
        str(POLICY_FILE),
        encoding="utf-8"
    )

    documents = loader.load()

    if not documents or not documents[0].page_content.strip():
        raise ValueError("Company policy document is empty.")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=75,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    if not chunks:
        raise ValueError("No document chunks were generated.")

    return chunks