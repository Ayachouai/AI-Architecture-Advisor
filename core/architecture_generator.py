"""
architecture_generator.py

Generates an architecture diagram based on
the recommended AI stack.
"""

from core.models import ArchitectureRecommendation


class ArchitectureGenerator:

    def generate(self, recommendation: ArchitectureRecommendation) -> str:

        diagram = []

        diagram.append("")
        diagram.append("=" * 50)
        diagram.append("Generated Architecture")
        diagram.append("=" * 50)
        diagram.append("")

        diagram.append("                    User")
        diagram.append("                      │")
        diagram.append("                      ▼")
        diagram.append("               Project Input")
        diagram.append("                      │")
        diagram.append("                      ▼")

        # Always start with the LLM
        diagram.append("                     LLM")

        services = []

        if recommendation.recommended_stack["Retrieval"]:
            services.append("Vector Database")

        if recommendation.recommended_stack["API"]:
            services.append("External API")

        if recommendation.recommended_stack["MCP"]:
            services.append("MCP Server")

        if recommendation.recommended_stack["Agent"]:
            services.append("Agent Workflow")

        if services:

            diagram.append("                 ┌────┴────┐")

            for service in services:
                diagram.append(f"                 ▼   {service}")

        diagram.append("                      │")
        diagram.append("                      ▼")
        diagram.append("               Final Response")

        return "\n".join(diagram)