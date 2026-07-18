from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

loader = TextLoader(
    "data/company_handbook.md",
    encoding="utf-8"
)

docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(docs)

embedding = HuggingFaceEmbeddings(
    model_name="intfloat/multilingual-e5-base"
)

db = Chroma.from_documents(
    chunks,
    embedding,
    persist_directory="db"
)

db.persist()

print(f"chunks={len(chunks)}")