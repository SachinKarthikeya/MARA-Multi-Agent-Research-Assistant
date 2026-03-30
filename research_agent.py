from search_web import search_info

def research(topic):
    results = search_info(topic)

    formatted = ""
    for r in results:
        formatted += f"Title: {r['title']}\n"
        formatted += f"Snippet: {r['snippet']}\n"
        formatted += f"Link: {r['link']}\n\n"

    return formatted