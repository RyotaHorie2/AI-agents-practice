from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import MarkdownHeaderTextSplitter

from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


DATA_DIR = Path("data")


documents = []


for file in DATA_DIR.glob("*.md"):

    print("loading:", file)

    loader = TextLoader(
        str(file),
        encoding="utf-8"
    )

    docs = loader.load()

    documents.extend(docs)


print("documents:", len(documents))


# Markdown見出し単位で分割
headers_to_split_on = [
    ("#", "step"),
    ("##", "section"),
    ("###", "subsection"),
]


splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=headers_to_split_on
)


chunks = []


for doc in documents:

    split_docs = splitter.split_text(
        doc.page_content
    )

    for chunk in split_docs:

        # 元ファイル情報を保持
        chunk.metadata["source"] = doc.metadata["source"]

        chunks.append(chunk)


print("chunks:", len(chunks))


embedding = HuggingFaceEmbeddings(
    model_name="intfloat/multilingual-e5-base"
)


# 既存DB削除して作り直し推奨
db = Chroma.from_documents(
    chunks,
    embedding,
    persist_directory="db"
)


print("Embedding完了")