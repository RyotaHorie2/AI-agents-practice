from pathlib import Path

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


BASE_DIR = Path(__file__).resolve().parent

DB_DIR = BASE_DIR / "db"


embedding = HuggingFaceEmbeddings(
    model_name="intfloat/multilingual-e5-base"
)


db = Chroma(
    persist_directory=str(DB_DIR),
    embedding_function=embedding,
)


print(
    "DB:",
    DB_DIR
)

print(
    "件数:",
    db._collection.count()
)


retriever = db.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k":8,
        "fetch_k":20
    }
)