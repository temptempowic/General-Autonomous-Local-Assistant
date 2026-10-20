from assistant.llm.base import LLMProvider
from assistant.tools.registry import ToolRegistry


class AssistantAgent:
    """Main orchestration layer for the AI assistant."""

    def __init__(
        self,
        llm: LLMProvider,
        tools: ToolRegistry | None = None,
    ) -> None:
        self.llm = llm
        self.tools = tools or ToolRegistry()

    def respond(self, user_message: str) -> str:
        tool_schemas = self.tools.get_schemas()

        response = self.llm.generate_with_tools(
            user_message,
            tool_schemas,
        )

        if not response.is_tool_call:
            return response.text or ""

        result = self.tools.execute(
            response.tool_name,
            **(response.tool_arguments or {}),
        )

        return str(result)