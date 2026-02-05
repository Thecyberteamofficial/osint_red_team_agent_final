# orchestrator.py
from datetime import datetime, timezone
import json

from osint_red_team_agent.agents.openai_osint import OpenAIOSINTAgent


class Orchestrator:
    def __init__(self, target, guardrails, execution_mode):
        self.target = target
        self.guardrails = guardrails
        self.execution_mode = execution_mode

        self.agents = [
            OpenAIOSINTAgent(
                name="SocialAgent",
                domain="social_media",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
            OpenAIOSINTAgent(
                name="BusinessAgent",
                domain="business_filings",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
            OpenAIOSINTAgent(
                name="CourtsAgent",
                domain="courts",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
            OpenAIOSINTAgent(
                name="LicenseAgent",
                domain="licenses",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
            OpenAIOSINTAgent(
                name="PropertyAgent",
                domain="property_records",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
        ]

    def run(self):
        """
        Execute all agents and collect results.
        """
        all_results = []
        
        print(f"\n🎯 Target: {self.target.full_name}")
        print(f"🔧 Execution Mode: {self.target.execution_mode}")
        print(f"\n📋 Running {len(self.agents)} agents...\n")
        
        for agent in self.agents:
            print(f"  ▶ Running {agent.name} ({agent.domain})...")
            try:
                agent_results = agent.run(self.target)
                if agent_results:
                    all_results.extend(agent_results)
                    print(f"    ✓ {agent.name} completed - Found {len(agent_results)} results")
                else:
                    print(f"    ℹ {agent.name} completed - No results found")
            except Exception as e:
                print(f"    ✗ {agent.name} failed: {str(e)}")
                continue
        
        # Compile final report
        report = {
            "target": self.target.full_name,
            "execution_mode": self.target.execution_mode,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "total_agents": len(self.agents),
            "total_findings": len(all_results),
            "results": all_results
        }
        
        return json.dumps(report, indent=2)

