from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass
class LLMResponse:
    """Standard response returned by an LLM provider."""

    text: str | None = None
    tool_name: str | None = None
    tool_arguments: dict[str, Any] | None = None

    @property
    def is_tool_call(self) -> bool:
        """Return True when the response requests a tool call."""
        return self.tool_name is not None


class LLMProvider(ABC):
    """Base interface for all LLM providers."""

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate a simple text response."""
        raise NotImplementedError

    def generate_with_tools(
        self,
        prompt: str,
        tools: list[dict[str, Any]],
    ) -> LLMResponse:
        """Generate a response with available tool schemas."""
        return LLMResponse(text=self.generate(prompt))