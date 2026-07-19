from pprint import pprint

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


DB_DIR = "src/rag/db"

embedding = HuggingFaceEmbeddings(
    model_name="intfloat/multilingual-e5-base"
)

db = Chroma(
    persist_directory=DB_DIR,
    embedding_function=embedding,
)

result = db.get(
    include=[
        "documents",
        "metadatas",
    ]
)

print("=" * 100)
print(f"Documents : {len(result['documents'])}")
print("=" * 100)

for i, (doc, meta) in enumerate(
    zip(result["documents"], result["metadatas"]),
    start=1,
):
    print(f"\n##### Document {i} #####")

    print("\n--- Metadata ---")
    pprint(meta)

    print("\n--- Content ---")
    print(doc[:500])

    print("-" * 100)