from src.tools.search_tool import search_existing_system


result = search_existing_system.invoke(
    "STEP12の売上集計処理について教えて"
)


print(result)