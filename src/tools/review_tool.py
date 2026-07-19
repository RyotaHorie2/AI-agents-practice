from langchain_core.tools import tool
from langchain_ollama import ChatOllama

from src.rag.retriever import retriever


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


@tool
def review_requirement(document: str) -> str:
    """
    移行要件定義書をレビューする。

    現行JCL/COBOL仕様と比較して、
    抜け漏れや確認事項を洗い出す。
    """


    # 現行仕様検索
    docs = retriever.invoke(
        document[:500]
    )


    context = ""

    for d in docs:

        context += f"""
STEP:
{d.metadata.get("step")}

SECTION:
{d.metadata.get("section")}

内容:
{d.page_content}

================

"""


    prompt = f"""

あなたは基幹システム移行PJのレビュアーです。

以下を確認してください。


# 現行仕様

{context}


# レビュー対象

{document}


以下の形式で回答してください。


## 不足項目

-


## 確認が必要な点

-


## 現行仕様との差分

-


以下は禁止です。

- 現行仕様書に存在しないDB名を書く
- 使用フレームワークを決める
- Java方式を決める
- 推測で設計する

記載する場合は必ず
「要確認」
としてください。

"""


    result = llm.invoke(prompt)


    return result.content