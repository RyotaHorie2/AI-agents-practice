from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="intfloat/multilingual-e5-base"
)

db = Chroma(
    persist_directory="db",
    embedding_function=embedding,
)

retriever = db.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k":8,
        "fetch_k":20
    }
) 

print(
    "件数:",
    db._collection.count()
)