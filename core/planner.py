"""
planner.py

Planner module for AI Architecture Advisor.

Uses the KeywordDetector to analyze a project
description and build a ProjectRequirements object.
"""

from core.keyword_detector import KeywordDetector
from core.models import ProjectRequirements


class Planner:
    """
    Planner Agent.

    Responsible for analyzing a project description
    and identifying the required AI capabilities.
    """

    def __init__(self):
        self.detector = KeywordDetector()

    def analyze(self, description: str) -> ProjectRequirements:

        detected = self.detector.detect(description)

        reasons = []

        if detected["needs_retrieval"]:
            reasons.append(
                "The project requires access to external knowledge or documents."
            )

        if detected["needs_api"]:
            reasons.append(
                "The project requires live data or business system integration."
            )

        if detected["needs_agent"]:
            reasons.append(
                "The project involves multi-step reasoning or autonomous execution."
            )

        if detected["needs_mcp"]:
            reasons.append(
                "The project may benefit from standardized tool connectivity."
            )

        if not reasons:
            reasons.append(
                "A simple LLM application is sufficient."
            )

        return ProjectRequirements(
            needs_llm=True,
            needs_retrieval=detected["needs_retrieval"],
            needs_api=detected["needs_api"],
            needs_mcp=detected["needs_mcp"],
            needs_agent=detected["needs_agent"],
            reason="\n".join(reasons),
        )