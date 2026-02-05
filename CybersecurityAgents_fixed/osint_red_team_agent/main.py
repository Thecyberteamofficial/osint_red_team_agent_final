# main.py
from osint_red_team_agent.core.guardrails import Guardrails
from osint_red_team_agent.core.orchestrator import Orchestrator
from osint_red_team_agent.core.target import Target
from osint_red_team_agent.core.execution_mode import ExecutionMode


def main():
    # Initialize guardrails with allowlist
    guardrails = Guardrails(
        allowlist_path="config/allowlist.yaml"
    )

    # Get target name from user or use default
    target_name = input("Enter the name of the person to search (or press Enter for 'John Doe'): ").strip()
    if not target_name:
        target_name = "John Doe"

    # Create target
    target = Target(
        full_name=target_name,
        execution_mode="LIVE",
        approved_scopes={}
    )

    # Create orchestrator
    orchestrator = Orchestrator(
        target=target,
        guardrails=guardrails,
        execution_mode=ExecutionMode.LIVE
    )

    print(f"\n🔍 Starting OSINT search for: {target_name}")
    print("=" * 60)

    # Run all agents
    results = orchestrator.run()

    print("\n" + "=" * 60)
    print("✅ OSINT Search Complete!")
    print("=" * 60)
    print("\nResults:")
    print(results)


if __name__ == "__main__":
    main()
