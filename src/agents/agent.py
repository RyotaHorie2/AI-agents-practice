from langchain_ollama import ChatOllama

from langchain.agents import create_agent

from src.tools.search_tool import search_existing_system
from src.tools.review_tool import review_requirement
from src.tools.generate_tool import create_migration_requirement


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


tools = [
    search_existing_system,
    review_requirement,
    create_migration_requirement
]


system_prompt = """
あなたは基幹システム移行PJを支援するAI Agentです。

必ず以下のルールでToolを利用してください。


【search_existing_system】

利用する条件:
- 現行JCL/COBOL仕様を確認したい場合
- STEP、プログラム、処理内容、入出力を確認する場合
- 「教えて」「調査して」「確認して」など現行仕様に関する質問


【review_requirement】

利用する条件:
- ユーザーが作成済みの要件定義書を渡した場合
- 抜け漏れ確認
- レビュー依頼


【create_migration_requirement】

利用する条件:
- 移行要件定義書を作成したい場合
- 現行仕様から要件書を作りたい場合


Toolを利用した結果だけを根拠に回答してください。
仕様書に存在しない内容は推測しないでください。
"""


agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt
)


def ask(message):

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ]
        }
    )

    return result["messages"][-1].content