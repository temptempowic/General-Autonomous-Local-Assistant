from .base import LLMProvider


class MockLLMProvider(LLMProvider):
    """Simple provider used for development and testing."""

    def generate(self, prompt: str) -> str:
        return f"Mock response: {prompt}"
