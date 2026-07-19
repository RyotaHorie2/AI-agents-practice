from langchain_ollama import ChatOllama
from src.rag.retriever import retriever

print("★★★★★ chat.py import ★★★★★")


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


def ask(question):

    print("★★★★★ ask() 実行 ★★★★★")

    docs = retriever.invoke(question)

    print("=" * 80)
    print("質問:", question)
    print("取得件数:", len(docs))


    for i, d in enumerate(docs):

        print(f"\n--- document {i+1} ---")
        print("metadata:", d.metadata)
        print(d.page_content[:500])


    # ★ Context作成はfor文の外
    context = ""

    for d in docs:

        context += f"""
====================
STEP:
{d.metadata.get('step')}

SECTION:
{d.metadata.get('section')}

SOURCE:
{d.metadata.get('source')}

CONTENT:
{d.page_content}

"""


    print("\n================ Context ================")
    print(context)
    print("=========================================\n")


    prompt = f"""
    あなたは現行JCL/COBOLシステム解析専用AIです。

    以下の仕様書断片だけを使用してください。

    仕様書:
    {context}


    質問:
    {question}


    回答ルール:

    1. 仕様書に書かれている事実だけ回答してください。

    2. 仕様書に存在しない処理、計算、条件、判断を追加してはいけません。

    3. 「可能性があります」
    「例えば」
    「想定されます」
    などの推測表現は禁止です。

    4. STEP間の関係を説明する場合も、仕様書に明記されている場合だけ説明してください。

    5. 不明な場合は必ず
    「仕様書に記載がありません」
    と回答してください。

    回答形式:

    【対象STEP】

    【処理内容】

    【入力】

    【出力】

    【備考】
    """


    result = llm.invoke(prompt)


    return result.content