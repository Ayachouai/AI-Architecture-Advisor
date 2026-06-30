"""
mermaid_generator.py

Generates a Mermaid diagram based on
the recommended AI architecture.
"""

from core.models import ArchitectureRecommendation


class MermaidGenerator:

    def generate(self, recommendation: ArchitectureRecommendation) -> str:

        lines = []

        lines.append("graph TD")

        lines.append("    User[User]")
        lines.append("    Input[Project Description]")
        lines.append("    LLM[LLM]")

        lines.append("    User --> Input")
        lines.append("    Input --> LLM")

        if recommendation.recommended_stack["Retrieval"]:
            lines.append("    VectorDB[Vector Database]")
            lines.append("    LLM --> VectorDB")

        if recommendation.recommended_stack["API"]:
            lines.append("    API[External API]")
            lines.append("    LLM --> API")

        if recommendation.recommended_stack["MCP"]:
            lines.append("    MCP[MCP Server]")
            lines.append("    LLM --> MCP")

        if recommendation.recommended_stack["Agent"]:
            lines.append("    Agent[Agent Workflow]")
            lines.append("    LLM --> Agent")

        lines.append("    Response[Final Response]")
        lines.append("    LLM --> Response")

        return "\n".join(lines)