from datetime import datetime

class Reporter:
    def generate(self, findings):
        return {
            "generated_at": datetime.utcnow().isoformat(),
            "summary": {
                "total_verified_findings": len(findings)
            },
            "findings": findings
        }
