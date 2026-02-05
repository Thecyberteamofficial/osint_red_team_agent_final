from .base import BaseAgent

class SocialAgent(BaseAgent):
    def collect(self, target):
        return self.guardrails.openai_agent.collect(
            target, scope="social_presence"
        )
