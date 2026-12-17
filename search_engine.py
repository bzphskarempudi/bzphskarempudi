import requests

def search_web(query: str, api_key: str, max_results: int = 5):
    response = requests.post(
        "https://api.tavily.com/search",
        json={
            "api_key": api_key,
            "query": query,
            "search_depth": "basic",
            "topic": "general",
            "max_results": max_results,
            "include_answer": False,
            "include_raw_content": False,
        },
        timeout=35,
    )
    if not response.ok:
        try:
            detail = response.json().get("detail", response.text)
        except Exception:
            detail = response.text
        raise RuntimeError(f"Tavily API error ({response.status_code}): {detail}")
    data = response.json()
    cleaned = []
    for item in data.get("results", []):
        url = item.get("url")
        if not url:
            continue
        cleaned.append({
            "title": item.get("title") or url,
            "url": url,
            "content": item.get("content") or "",
        })
    return cleaned
