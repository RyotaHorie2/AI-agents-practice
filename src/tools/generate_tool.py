from langchain_core.tools import tool

from langchain_ollama import ChatOllama

from src.tools.search_tool import search_existing_system



llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)



@tool
def create_migration_requirement(
    condition: str
) -> str:
    """
    現行ホスト資産から
    オープン化PJ要件定義書を作成するTool
    """


    context = search_existing_system.invoke(
        condition
    )


    prompt = f"""

以下の現行システム情報から
オープン化PJ向け要件定義書を作成してください。


現行情報:

{context}


条件:

{condition}


Markdown形式で作成してください。

章:

1. 背景
2. 目的
3. 現行システム概要
4. 移行対象機能
5. 機能要件
6. 非機能要件
7. 移行要件
8. 運用要件


"""


    result = llm.invoke(prompt)

    return result.content