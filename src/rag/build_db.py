from pathlib import Path
import re

from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


# ===============================
# 設定
# ===============================

DATA_DIR = Path("../data")
DB_DIR = "db"

# H1,H2単位で分割
headers = [
    ("#", "step"),
    ("##", "section"),
]

header_splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=headers
)

# コードブロック用
code_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50,
)

documents = []

# ===============================
# Markdown読込
# ===============================

for md_file in DATA_DIR.glob("*.md"):

    print(f"Loading : {md_file.name}")

    text = md_file.read_text(
        encoding="utf-8"
    )

    docs = header_splitter.split_text(text)

    for doc in docs:

        # --------------------------
        # STEP
        # --------------------------

        header = doc.metadata.get("step", "")

        step = ""
        title = ""

        m = re.match(r"(STEP\d+)\s*(.*)", header)

        if m:
            step = m.group(1)
            title = m.group(2)

        doc.metadata["step"] = step
        doc.metadata["title"] = title
        doc.metadata["source"] = md_file.name

        # --------------------------
        # COBOL Program
        # --------------------------

        m = re.search(
            r"PROGRAM-ID\.\s*([A-Z0-9-]+)",
            doc.page_content,
            re.I,
        )

        if m:
            doc.metadata["program"] = m.group(1)
            doc.metadata["language"] = "COBOL"

        # --------------------------
        # EXEC PGM
        # --------------------------

        m = re.search(
            r"EXEC\s+PGM=([A-Z0-9-]+)",
            doc.page_content,
            re.I,
        )

        if m:
            doc.metadata["jcl_exec"] = m.group(1)
            doc.metadata["language"] = "JCL"

        # --------------------------
        # sectionで判定
        # --------------------------

        section = doc.metadata.get("section", "")

        # COBOL/JCLだけさらに細かく分割
        if (
            section in ("COBOLプログラム", "JCL")
            or "```" in doc.page_content
        ):

            chunks = code_splitter.split_documents([doc])

            for i, chunk in enumerate(chunks):
                chunk.metadata["chunk"] = i + 1
                documents.append(chunk)

        else:

            doc.metadata["chunk"] = 1
            documents.append(doc)

# ===============================
# Embedding
# ===============================

embedding = HuggingFaceEmbeddings(
    model_name="intfloat/multilingual-e5-base"
)

# ===============================
# Chroma
# ===============================

db = Chroma.from_documents(
    documents=documents,
    embedding=embedding,
    persist_directory=DB_DIR,
)

print("--------------------------------")
print(f"Documents : {len(documents)}")
print(f"DB        : {DB_DIR}")
print("--------------------------------")

# デバッグ表示
for d in documents[:5]:
    print("=" * 80)
    print(d.metadata)
    print(d.page_content[:200])