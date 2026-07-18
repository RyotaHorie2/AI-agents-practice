from langchain_ollama import ChatOllama

from .retriever import retriever

llm = ChatOllama(
    model="llama3.1",
    temperature=0,
)

def ask(question):

    docs = retriever.invoke(question)

    context = ""

    for d in docs:

        meta = d.metadata

        context += f"""
STEP : {meta.get("step")}

Section : {meta.get("section")}

Program : {meta.get("program","")}

JCL : {meta.get("jcl_exec","")}

{d.page_content}

-------------------------
"""

    prompt = f"""
あなたはJCL・COBOLの仕様書を回答するAIです。

必ず検索結果のみを根拠に回答してください。

検索結果

{context}

質問

{question}
"""

    result = llm.invoke(prompt)

    return result.content