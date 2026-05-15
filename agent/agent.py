from mcp_client.mcp_client import MCPClient

class CustomerSupportAgent:
    def __init__(self):
        self.mcp = MCPClient()

    def generate_response(self, user_prompt: str) -> dict:
        context = self.mcp.get_context(user_prompt)

        if context:
            # Use a warm, positive tone when we have useful info
            if "return" in user_prompt.lower():
                answer = f"Great news! {context} We're happy to help."
            elif "refund" in user_prompt.lower():
                answer = f"Absolutely! {context} We'll take care of you."
            else:
                answer = f"Here's what I found: {context} Hope that helps!"
        else:
            # For unknown queries, stay neutral and helpful – no apology
            answer = "I don't have information on that topic. Please contact support for further assistance."

        return {
            "text": answer,
            "context_used": bool(context),
            "model": "mock-agent-v1"
        }