from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_and_split_documents():

    loader = TextLoader("knowledge_base/company_policies.txt")

    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=250,
        chunk_overlap=30
    )

    chunks = text_splitter.split_documents(documents)

    return chunks