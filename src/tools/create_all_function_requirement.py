from langchain_core.tools import tool
from langchain_ollama import ChatOllama

from src.rag.retriever import db
from src.export.excel_generator import create_requirement_excel

import re
import json


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0,
    format="json"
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
                "step": meta.get("step"),
                "title": meta.get("title"),
                "section": meta.get("section"),
                "source": meta.get("source"),
                "program": meta.get("program"),
                "language": meta.get("language"),
                "jcl_exec": meta.get("jcl_exec"),
                "content": doc
            }
        )



    functions=[]


    # STEPごと解析

    for step, contents in steps.items():

        context = ""

        for c in contents:

            context += f"""

    STEP:
    {c.get("step")}

    TITLE:
    {c.get("title")}

    SECTION:
    {c.get("section")}

    SOURCE:
    {c.get("source")}

    PROGRAM:
    {c.get("program")}

    LANGUAGE:
    {c.get("language")}

    JCL:
    {c.get("jcl_exec")}

    CONTENT:
    {c.get("content")}

    """

        prompt=f"""

あなたは基幹システム移行PJの
システムアナリストです。


以下のSTEP仕様から
機能要件を抽出してください。

ルール:

- STEP番号とタイトルはmetadataを正として利用する
- 機能名はtitleを使用する
- 新しい機能名を作成しない
- metadataにない情報を推測しない
- COBOL/JCLは実装情報として扱い、機能概要には混ぜない


STEP:
{step}


仕様:
{context}


JSON:

{{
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
                "summary": text,
                "input": [],
                "output": [],
                "processing": []
            }


        # metadataから機能名を設定
        title = next(
        (
            c.get("title")
            for c in contents
            if c.get("title")
        ),
        step
        )

        requirement["function_name"] = title
        
        print("STEP:", step)
        print("REQUIREMENT:", requirement)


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

