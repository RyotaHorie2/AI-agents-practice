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

利用可能なTool:

- search_existing_system
  現行JCL/COBOL仕様検索

- review_requirement
  要件定義書レビュー

- create_migration_requirement
  移行要件定義書作成

質問内容に応じて適切なToolを利用してください。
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