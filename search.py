from duckduckgo_search import DDGS

def should_search(text: str) -> bool:
    triggers = ["найди", "поищи", "новости", "что такое", "погода", "когда"]
    return any(t in text.lower() for t in triggers)

def search(query: str, max_results: int = 3) -> str:
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=max_results))
    
    if not results:
        return "Ничего не найдено."
    
    output = ""
    for r in results:
        output += f"**{r['title']}**\n{r['body']}\n{r['href']}\n\n"
    return output