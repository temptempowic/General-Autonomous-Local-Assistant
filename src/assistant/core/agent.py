from assistant.llm.base import LLMProvider


class AssistantAgent:
    """Main orchestration layer for the AI assistant."""

    def __init__(self, llm: LLMProvider) -> None:
        self.llm = llm

    def respond(self, user_message: str) -> str:
        return self.llm.generate(user_message)
