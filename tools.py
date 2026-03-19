from agents.tool import WebSearchTool, FileSearchTool, function_tool

from config import vector_store, TAVILY_API_KEY

space_assistant_tools = {
    "web_search": WebSearchTool(),
    "file_search": FileSearchTool(
        vector_store_ids=[vector_store.id],
        max_num_results=3
    )
}

if TAVILY_API_KEY:
    from tavily import TavilyClient

    _tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

    @function_tool
    def tavily_web_search(query: str) -> str:
        """Search the web using Tavily for real-time information about space missions, discoveries, and events."""
        response = _tavily_client.search(query=query, max_results=5, search_depth="advanced")
        results = []
        for r in response["results"]:
            results.append(f"{r['title']}\n{r['url']}\n{r['content']}")
        return "\n\n".join(results) if results else "No results found."

    space_assistant_tools["tavily_web_search"] = tavily_web_search
