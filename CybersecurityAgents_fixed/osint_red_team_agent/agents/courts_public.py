from .base import BaseAgent

class CourtsAgent(BaseAgent):
    def collect(self, target):
        return self.guardrails.openai_agent.collect(
            target, scope="court_records"
        )
