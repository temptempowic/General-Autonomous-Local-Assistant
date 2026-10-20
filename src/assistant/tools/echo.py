from typing import Any

from pydantic import BaseModel, Field

from assistant.tools.base import Tool


class EchoToolArgs(BaseModel):
    message: str = Field(min_length=1)


class EchoTool(Tool):
    name = "echo"
    description = "Returns the provided message."
    args_schema = EchoToolArgs

    def execute(self, **kwargs: Any) -> str:
        message = kwargs["message"]
        return message