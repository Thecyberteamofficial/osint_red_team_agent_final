# guardrails.py
from pathlib import Path
import yaml


class Guardrails:
    def __init__(self, allowlist_path: str):
        # ✅ Anchor path to this file's location
        base_dir = Path(__file__).resolve().parent.parent
        full_path = base_dir / allowlist_path

        if not full_path.exists():
            raise FileNotFoundError(f"Allowlist not found at: {full_path}")

        with open(full_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)

        self.public_sources = config.get("public_sources", {})
        self.blocked = config.get("blocked", {})

    def is_domain_allowed(self, domain: str) -> bool:
        """
        Check if a domain category is allowed.
        Domain can be a category name (e.g., 'social_media') or a URL.
        """
        # Check if domain is a category in public_sources
        if domain in self.public_sources:
            return True
        
        # Check if domain is a URL that matches any allowed pattern
        for category in self.public_sources.values():
            for allowed in category:
                if domain.endswith(allowed.replace("*", "")):
                    return True
        return False

    def consent_required(self) -> bool:
        return self.blocked.get("requires_login", False)
