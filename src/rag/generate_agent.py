from langchain_ollama import ChatOllama

from retriever import retriever


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


GENERATE_TEMPLATE = """

あなたはホストシステムから
オープン系へ移行するPJの
要件定義書作成担当です。

現行仕様書を分析し、
オープン化PJ向けの要件定義書の
ドラフトを作成してください。


# 出力形式

Markdown形式


# 必須章


# 1. プロジェクト概要

## 背景

## 目的


# 2. 現行システム概要

## 業務概要

## 現行構成


# 3. 移行対象機能

## 機能一覧

## バッチ処理一覧


# 4. 機能要件

## 入力

## 処理

## 出力


# 5. 非機能要件

## 性能

## 可用性

## 障害対応


# 6. 移行要件

## データ移行

## 切替方式

## 並行稼働


# 現行システム情報

{context}


# 作成条件

{condition}

"""


def generate(condition):

    # 現行仕様検索

    docs = retriever.invoke(
        condition
    )


    context = "\n\n".join(
        [
            f"""
STEP:
{d.metadata.get("step")}

PROGRAM:
{d.metadata.get("program","")}

SECTION:
{d.metadata.get("section")}

内容:
{d.page_content}
"""
            for d in docs
        ]
    )


    prompt = GENERATE_TEMPLATE.format(
        context=context,
        condition=condition
    )


    result = llm.invoke(prompt)


    return result.content