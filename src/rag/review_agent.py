from langchain_ollama import ChatOllama

from retriever import retriever


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


REVIEW_TEMPLATE = """

あなたはホストシステムからオープン系へ
移行するPJのレビュアーです。

以下の観点で要件定義書をレビューしてください。

# レビュー観点

## 1. 業務移行

- 現行処理が漏れなく移行されるか
- バッチ処理の考慮があるか
- 処理タイミングが定義されているか


## 2. 機能要件

- 入力
- 出力
- 業務ルール
- エラー処理

が定義されているか


## 3. 非機能要件

- 性能
- 可用性
- 障害対応
- バックアップ
- 運用監視


## 4. 移行要件

- データ移行
- 並行稼働
- 切替方式
- リカバリ


不足しているものは
「不足」
として一覧化してください。


# 現行ホスト仕様

{context}


# レビュー対象要件定義書

{document}


"""



def review(document):

    # 関連仕様検索
    docs = retriever.invoke(
        document
    )


    context = "\n\n".join(
        [
            f"""
STEP:{d.metadata.get("step")}

SECTION:
{d.metadata.get("section")}

内容:
{d.page_content}
"""
            for d in docs
        ]
    )


    prompt = REVIEW_TEMPLATE.format(
        context=context,
        document=document
    )


    result = llm.invoke(prompt)


    return result.content