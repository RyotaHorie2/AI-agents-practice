from langchain_core.tools import tool
from langchain_ollama import ChatOllama

from src.rag.retriever import db

import re
import json


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)



@tool
def create_all_function_requirement()->str:
    """
    data配下の現行仕様全体から
    システム機能一覧を作成する
    """


    # 全文書取得
    result = db.get(
        include=[
            "documents",
            "metadatas"
        ]
    )


    steps = {}


    # STEP単位にまとめる
    for doc, meta in zip(
        result["documents"],
        result["metadatas"]
    ):

        step = meta.get("step")

        if step not in steps:
            steps[step] = []


        steps[step].append(
            {
                "section":meta.get("section"),
                "source":meta.get("source"),
                "content":doc
            }
        )



    functions=[]


    # STEPごと解析

    for step, contents in steps.items():


        context=""


        for c in contents:

            context += f"""

SECTION:
{c["section"]}

SOURCE:
{c["source"]}

CONTENT:
{c["content"]}

"""


        prompt=f"""

あなたは基幹システム移行PJの
システムアナリストです。


以下のSTEP仕様から
機能要件を抽出してください。


STEP:
{step}


仕様:
{context}


ルール:

- 現行仕様に存在する機能だけ
- 推測禁止
- 不明は要確認
- 設計内容を書かない


JSON:

{{
"function_name":"",
"summary":"",
"input":[],
"output":[],
"processing":[]
}}

"""


        response = llm.invoke(prompt)


        text = response.content


        # ```json ```を除去
        text = re.sub(
            r"```json",
            "",
            text
        )

        text = re.sub(
            r"```",
            "",
            text
        )


        try:

            requirement = json.loads(
                text.strip()
            )

        except Exception:

            requirement = {
                "function_name": step,
                "summary": text,
                "input": [],
                "output": [],
                "processing": []
            }


        functions.append(
            {
                "step": step,
                **requirement
            }
        )

    filename = "function_requirement.xlsx"


    create_requirement_excel(
        {
            "functional": functions,
            "non_functional": [],
            "data": [],
            "interface": []
        },
        filename
    )


    return filename

