from src.rag.retriever import retriever


docs = retriever.invoke(
    "ST11 顧客更新"
)


for d in docs:

    print("====================")

    print(d.metadata)

    print(
        d.page_content[:500]
    )