from langchain_core.tools import tool
from langchain_ollama import ChatOllama

from src.rag.retriever import retriever


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)



@tool
def create_migration_requirement(condition: str) -> str:
    """
    JCL/COBOL現行仕様を元に、
    オープン系移行の要件定義書ベースを作成する。
    """


    docs = retriever.invoke(
        condition
    )


    context = ""

    for d in docs:

        context += f"""

STEP:
{d.metadata.get("step")}

SECTION:
{d.metadata.get("section")}

SOURCE:
{d.metadata.get("source")}

内容:
{d.page_content}

"""


    prompt = f"""

あなたは基幹システム移行PJのシステムアナリストです。

以下の現行仕様を元に、
Java等オープン系への移行要件定義書のドラフトを作成してください。


# 現行仕様

{context}


# 条件

{condition}


以下の形式で作成してください。


# 移行対象機能

## 現行処理概要


## 入力


## 出力


## 処理ロジック


## 移行時確認事項


## 非機能確認事項



仕様書にない内容は
「要確認」
としてください。

"""


    result = llm.invoke(prompt)


    return result.content