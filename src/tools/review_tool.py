from langchain_core.tools import tool

from langchain_ollama import ChatOllama


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)



@tool
def review_requirement(
    requirement: str
) -> str:
    """
    オープン化PJの要件定義書をレビューするTool
    """

    prompt = f"""

あなたは基幹システム移行PJの
レビュアーです。

以下の要件定義書をレビューしてください。


確認項目:

- 現行機能移行漏れ
- バッチ処理漏れ
- データ移行
- 障害対応
- 非機能要件
- 運用設計


対象:

{requirement}

不足事項を一覧化してください。

"""


    result = llm.invoke(prompt)

    return result.content