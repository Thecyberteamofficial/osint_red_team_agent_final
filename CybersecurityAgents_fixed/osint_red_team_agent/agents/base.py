class BaseAgent:
    def __init__(self, name, domain, guardrails, execution_mode):
        self.name = name
        self.domain = domain
        self.guardrails = guardrails
        self.execution_mode = execution_mode

    def run(self, target):
        raise NotImplementedError("Agents must implement run()")
