import os
from tavily import TavilyClient
from typing import List, Dict, Any

class TavilyService:
    def __init__(self, api_key: str):
        self.client = TavilyClient(api_key=api_key)

    def search(self, query: str) -> List[Dict[str, Any]]:
        """
        Search Tavily for relevant articles. Returns top 5 results.
        """
        response = self.client.search(
            query=query, 
            search_depth="advanced", 
            max_results=5,
            include_images=False,
            include_raw_content=True
        )
        return response.get("results", [])

    def extract(self, urls: List[str]) -> List[Dict[str, Any]]:
        """
        Extract complete text from urls when needed.
        """
        # Tavily extract API expects a list of urls
        response = self.client.extract(urls=urls)
        return response.get("results", [])
