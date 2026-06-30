"""
decision_engine.py

Generates architecture recommendations.
"""

from core.models import (
    ArchitectureRecommendation,
    ProjectRequirements,
)


class DecisionEngine:

    def recommend(
        self,
        requirements: ProjectRequirements,
    ) -> ArchitectureRecommendation:

        stack = {
            "LLM": requirements.needs_llm,
            "Retrieval": requirements.needs_retrieval,
            "API": requirements.needs_api,
            "MCP": requirements.needs_mcp,
            "Agent": requirements.needs_agent,
        }

        if requirements.needs_agent:
            project_type = "Agentic AI System"

        elif requirements.needs_retrieval and requirements.needs_api:
            project_type = "Knowledge Assistant"

        elif requirements.needs_retrieval:
            project_type = "RAG Application"

        else:
            project_type = "Simple LLM Application"

        confidence = 60

        if requirements.needs_retrieval:
            confidence += 10

        if requirements.needs_api:
            confidence += 10

        if requirements.needs_agent:
            confidence += 10

        if requirements.needs_mcp:
            confidence += 10

        confidence = min(confidence, 100)

        next_steps = []

        if requirements.needs_llm:
            next_steps.append("Select an LLM provider")

        if requirements.needs_retrieval:
            next_steps.append("Add a vector database")

        if requirements.needs_api:
            next_steps.append("Connect external APIs")

        if requirements.needs_agent:
            next_steps.append("Design an agent workflow")

        if requirements.needs_mcp:
            next_steps.append("Implement MCP connectivity")

        return ArchitectureRecommendation(
            project_type=project_type,
            confidence=confidence,
            recommended_stack=stack,
            reason=requirements.reason,
            next_steps=next_steps,
        )