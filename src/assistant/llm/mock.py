from typing import Any

from .base import LLMProvider, LLMResponse


class MockLLMProvider(LLMProvider):
    """Simple provider used for development and testing."""

    def generate(self, prompt: str) -> str:
        return f"Mock response: {prompt}"

    def generate_with_tools(
        self,
        prompt: str,
        tools: list[dict[str, Any]],
    ) -> LLMResponse:
        """Simulate a tool call for testing."""
        if prompt == "TEST_SEND_SMS":
            return LLMResponse(
                tool_name="send_sms",
                tool_arguments={
                    "phone_number": "+99365000000",
                    "message": "Salam, bu test SMS-dir.",
                    },
            )   

        if prompt == "TEST_TOOL_CALL":
            return LLMResponse(
                tool_name="echo",
                tool_arguments={"message": "Tool call successful"},
            )

        return LLMResponse(text=self.generate(prompt))