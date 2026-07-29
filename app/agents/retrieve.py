from app.services.tavily_service import TavilyService
import os

def extract_full_text(documents: list) -> list:
    """
    Checks if a document seems like a summary (short content) and tries to extract it using Tavily Extract API.
    In practice, Tavily advanced search with raw_content might have full text, but we check length.
    """
    api_key = os.getenv("TAVILY_API_KEY", "")
    tavily = TavilyService(api_key=api_key)
    
    urls_to_extract = []
    for doc in documents:
        if len(doc.get("content", "")) < 500: # Threshold for summary
            urls_to_extract.append(doc["url"])
            
    if urls_to_extract:
        try:
            extracted = tavily.extract(urls_to_extract)
            extract_map = {res["url"]: res.get("raw_content", res.get("content", "")) for res in extracted}
            for doc in documents:
                if doc["url"] in extract_map and extract_map[doc["url"]]:
                    doc["content"] = extract_map[doc["url"]]
        except Exception as e:
            print(f"Extraction failed: {e}")
            
    return documents

def build_context(documents: list) -> str:
    context_parts = []
    for doc in documents:
        content = doc.get('content', '')
        # Truncate content to avoid exceeding LLM token limits
        if len(content) > 5000:
            content = content[:5000] + "\n... [TRUNCATED FOR LENGTH]"
            
        context_parts.append(f"Title: {doc.get('title', 'N/A')}\nSource: {doc.get('url', 'N/A')}\nContent: {content}")
    return "\n\n---\n\n".join(context_parts)
