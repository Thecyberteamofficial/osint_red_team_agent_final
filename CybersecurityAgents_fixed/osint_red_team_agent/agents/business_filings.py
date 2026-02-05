from .base import BaseAgent

class BusinessAgent(BaseAgent):
    def collect(self, target):
        return self.guardrails.openai_agent.collect(
            target, scope="business_filings"
        )
