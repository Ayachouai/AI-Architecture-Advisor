"""
keyword_detector.py

Detects AI capabilities from project descriptions.
"""


class KeywordDetector:

    def __init__(self):

        self.retrieval_keywords = {
            "document",
            "documents",
            "policy",
            "policies",
            "knowledge",
            "manual",
            "faq",
            "guide"
        }

        self.api_keywords = {
            "api",
            "database",
            "balance",
            "status",
            "ticket",
            "tickets",
            "crm",
            "leave",
            "order"
        }

        self.agent_keywords = {
            "workflow",
            "multi-step",
            "autonomous",
            "planning",
            "coordinate"
        }

        self.mcp_keywords = {
            "mcp",
            "multiple tools",
            "shared context"
        }

    def detect(self, text):

        text = text.lower()

        return {

            "needs_retrieval": any(
                keyword in text
                for keyword in self.retrieval_keywords
            ),

            "needs_api": any(
                keyword in text
                for keyword in self.api_keywords
            ),

            "needs_agent": any(
                keyword in text
                for keyword in self.agent_keywords
            ),

            "needs_mcp": any(
                keyword in text
                for keyword in self.mcp_keywords
            )

        }