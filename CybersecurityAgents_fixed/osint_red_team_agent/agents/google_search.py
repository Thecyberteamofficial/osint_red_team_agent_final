from .base import BaseAgent
import requests

class GoogleSearchAgent(BaseAgent):
    AGENT_NAME = "google_search"
    REQUIRED_SCOPE = "professional_presence"

    def __init__(self, guardrails, api_key, cx, max_results=5):
        super().__init__(guardrails)
        self.api_key = api_key
        self.cx = cx
        self.max_results = max_results
        self.base_url = "https://www.googleapis.com/customsearch/v1"

    def collect(self, target):
        if self.REQUIRED_SCOPE not in target.approved_scopes:
            return []

        if not self.guardrails.source_allowed(self.base_url):
            return []

        params = {
            "key": self.api_key,
            "cx": self.cx,
            "q": target.full_name,
            "num": self.max_results,
        }

        try:
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
        except Exception:
            return []

        results = []
        for item in data.get("items", []):
            results.append({
                "type": "search_result",
                "subject": target.full_name,
                "title": item.get("title"),
                "snippet": item.get("snippet"),
                "url": item.get("link"),
                "source": "Google Custom Search API",
                "confidence": 0.7
            })

        return results
