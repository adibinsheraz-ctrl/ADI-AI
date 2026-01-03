from duckduckgo_search import ddg

def search_web(query: str, max_results: int = 3):
    try:
        results = ddg(query, max_results=max_results)
        return results
    except Exception as e:
        print(f"Search error: {e}")
        return []

def format_search_results(results):
    if not results:
        return "No search results found."
    formatted = "Search Results:\n"
    for r in results:
        formatted += f"- {r['title']}: {r['body']} ({r['href']})\n"
    return formatted
