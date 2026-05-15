# Mock MCP Client – simulates fetching context from a Model Context Protocol server

class MCPClient:
    def __init__(self):
        # Simulated knowledge base
        self.knowledge_base = {
            "return_policy": "Our return policy allows returns within 30 days of purchase. Items must be unused.",
            "refund": "Refunds are processed within 5-7 business days after we receive the returned item.",
            "shipping": "Standard shipping takes 3-5 business days."
        }

    def get_context(self, query: str) -> str:
        """Return relevant context based on the query."""
        query_lower = query.lower()
        if "return" in query_lower or "policy" in query_lower:
            return self.knowledge_base["return_policy"]
        elif "refund" in query_lower:
            return self.knowledge_base["refund"]
        elif "shipping" in query_lower:
            return self.knowledge_base["shipping"]
        else:
            return ""