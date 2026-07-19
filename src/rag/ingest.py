from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings



# Markdown配置場所
DATA_DIR = Path("data")


docs = []


for file in DATA_DIR.glob("*.md"):

    print("loading:", file)

    loader = TextLoader(
        str(file),
        encoding="utf-8"
    )

    loaded = loader.load()

    # metadata追加
    for doc in loaded:
        doc.metadata["source"] = file.name

    docs.extend(loaded)



print(
    "documents:",
    len(docs)
)



splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)


chunks = splitter.split_documents(
    docs
)


print(
    "chunks:",
    len(chunks)
)



embedding = HuggingFaceEmbeddings(
    model_name="intfloat/multilingual-e5-base"
)



db = Chroma.from_documents(
    chunks,
    embedding,
    persist_directory="db"
)


db.persist()


print("Embedding完了")