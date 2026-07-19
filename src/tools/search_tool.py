from langchain_core.tools import tool

from src.rag.retriever import retriever


@tool
def search_existing_system(question: str) -> str:
    """
    JCL/COBOL仕様書から現行システムの情報を検索する。

    STEP処理概要、
    JCL、
    COBOL処理、
    入出力項目、
    プログラム仕様
    を調査するときに使用する。
    """

    docs = retriever.invoke(question)

    if not docs:
        return "仕様書に記載がありません"


    context = ""

    for d in docs:

        context += f"""
====================

STEP:
{d.metadata.get("step")}

SECTION:
{d.metadata.get("section")}

SOURCE:
{d.metadata.get("source")}

内容:
{d.page_content}

"""


    return context