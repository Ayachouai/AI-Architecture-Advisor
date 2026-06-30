"""
main.py

Entry point for AI Architecture Advisor.
"""

from core.planner import Planner
from core.decision_engine import DecisionEngine
from core.architecture_generator import ArchitectureGenerator
from core.report_generator import ReportGenerator


def get_multiline_input():
    """
    Read multiline user input until END is entered.
    """
    print("\nDescribe your AI project.")
    print("Type 'END' on a new line when you are finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    return "\n".join(lines)


def print_header():
    print("=" * 60)
    print("              AI Architecture Advisor")
    print("=" * 60)


def print_recommendation(recommendation):

    print("\n")
    print("=" * 60)
    print("Architecture Recommendation")
    print("=" * 60)

    print(f"\nProject Type:")
    print(f"{recommendation.project_type}")

    print(f"\nConfidence:")
    print(f"{recommendation.confidence}%")

    print("\nRecommended Stack")
    print("-" * 30)

    for component, enabled in recommendation.recommended_stack.items():

        status = "✅ YES" if enabled else "❌ NO"

        print(f"{component:<12} {status}")

    print("\nReason")
    print("-" * 30)

    print(recommendation.reason)

    print("\nNext Steps")
    print("-" * 30)

    for step in recommendation.next_steps:
        print(f"• {step}")


def main():

    # Header
    print_header()

    # User Input
    description = get_multiline_input()

    # Planner
    planner = Planner()
    requirements = planner.analyze(description)

    # Decision Engine
    engine = DecisionEngine()
    recommendation = engine.recommend(requirements)

    # Architecture Generator
    architecture_generator = ArchitectureGenerator()
    diagram = architecture_generator.generate(recommendation)

    # Display Recommendation
    print_recommendation(recommendation)

    # Display Architecture
    print("\n")
    print(diagram)

    # Report Generator
    report_generator = ReportGenerator()
    report_path = report_generator.generate(
        recommendation,
        diagram
    )

    print("\n")
    print("=" * 60)
    print("Report Generated Successfully")
    print("=" * 60)
    print(f"\nReport saved to: {report_path}")

    print("\n")
    print("=" * 60)
    print("Analysis Completed Successfully")
    print("=" * 60)


if __name__ == "__main__":
    main()