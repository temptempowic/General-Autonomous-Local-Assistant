from abc import ABC, abstractmethod
from typing import Any, Type

from pydantic import BaseModel


class Tool(ABC):
    """Base interface for assistant tools."""

    name: str
    description: str
    args_schema: Type[BaseModel] | None = None

    def validate_args(self, **kwargs: Any) -> dict[str, Any]:
        """Validate tool arguments using the configured Pydantic schema."""
        if self.args_schema is None:
            return kwargs

        validated = self.args_schema.model_validate(kwargs)
        return validated.model_dump()

    def run(self, **kwargs: Any) -> Any:
        """Validate arguments and execute the tool."""
        validated_args = self.validate_args(**kwargs)
        return self.execute(**validated_args)

    def get_schema(self) -> dict[str, Any]:
        """Return the tool schema for the LLM."""
        if self.args_schema is None:
            return {
                "name": self.name,
                "description": self.description,
                "parameters": {},
            }
    
        return {
            "name": self.name,
            "description": self.description,
            "parameters": self.args_schema.model_json_schema(),
        }

    @abstractmethod
    def execute(self, **kwargs: Any) -> Any:
        """Execute the tool with validated arguments."""
        raise NotImplementedError