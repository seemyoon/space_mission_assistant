from agents.tool import WebSearchTool, FileSearchTool

from config import vector_store

space_assistant_tools = {
    "web_search": WebSearchTool(),
    "file_search": FileSearchTool(
        vector_store_ids=[vector_store.id],
        max_num_results=3
    )
}
