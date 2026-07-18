from langchain_core.tools import tool

from src.rag.retriever import retriever


@tool
def search_existing_system(
    keyword: str
) -> str:
    """
    現行ホストシステム(JCL/COBOL)
    の仕様を検索するTool
    """

    docs = retriever.invoke(keyword)

    result = []

    for d in docs:

        result.append(
            f"""
STEP:
{d.metadata.get("step")}

PROGRAM:
{d.metadata.get("program","")}

SECTION:
{d.metadata.get("section")}

CONTENT:
{d.page_content}
"""
        )

    return "\n\n".join(result)