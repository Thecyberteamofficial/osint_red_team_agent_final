from .base import BaseAgent

class LicenseAgent(BaseAgent):
    def collect(self, target):
        return self.guardrails.openai_agent.collect(
            target, scope="licenses"
        )
