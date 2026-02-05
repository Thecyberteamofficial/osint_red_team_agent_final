from .base import BaseAgent

class PropertyAgent(BaseAgent):
    def collect(self, target):
        return self.guardrails.openai_agent.collect(
            target, scope="property_records"
        )
