# osint_red_team_agent/core/target.py
class Target:
    def __init__(self, full_name: str, execution_mode: str = "CONSENTED", approved_scopes: dict = None):
        """
        full_name: Name of the person or entity to run OSINT against.
        execution_mode: 'CONSENTED' or 'LIVE'.
        approved_scopes: Dict of allowed source categories from guardrails.
        """
        self.full_name = full_name
        self.execution_mode = execution_mode
        self.approved_scopes = approved_scopes or {}
        # Add consent property (True for consented/live modes)
        self.consent = True
        # Add display_name for agent compatibility
        self.display_name = full_name

    def __repr__(self):
        return f"<Target {self.full_name} mode={self.execution_mode}>"
