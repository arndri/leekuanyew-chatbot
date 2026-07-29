from app.services.tavily_service import TavilyService
from app.config import Settings
import os

def search_documents(query: str):
    # Retrieve api key from env or settings
    api_key = os.getenv("TAVILY_API_KEY", "")
    tavily = TavilyService(api_key=api_key)
    
    results = tavily.search(query)
    
    documents = []
    for res in results:
        documents.append({
            "title": res.get("title", ""),
            "url": res.get("url", ""),
            "content": res.get("raw_content", res.get("content", ""))
        })
    return documents
