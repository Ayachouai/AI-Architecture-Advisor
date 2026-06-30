"""
models.py

Shared data models for AI Architecture Advisor.
"""

from dataclasses import dataclass


@dataclass
class ProjectRequirements:
    """
    Represents the detected project requirements.
    """

    needs_llm: bool
    needs_retrieval: bool
    needs_api: bool
    needs_mcp: bool
    needs_agent: bool
    reason: str


@dataclass
class ArchitectureRecommendation:
    """
    Represents the final recommendation.
    """

    project_type: str
    confidence: int
    recommended_stack: dict
    reason: str
    next_steps: list