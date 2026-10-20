from typing import Any

from pydantic import BaseModel, Field

from assistant.sms.base import SMSTransport
from assistant.tools.base import Tool


class SendSMSArgs(BaseModel):
    phone_number: str = Field(min_length=7, max_length=20)
    message: str = Field(min_length=1, max_length=160)


class SendSMSTool(Tool):
    """Tool for sending SMS messages."""

    name = "send_sms"
    description = "Send an SMS message to a phone number."
    args_schema = SendSMSArgs

    def __init__(self, transport: SMSTransport) -> None:
        self.transport = transport

    def execute(self, **kwargs: Any) -> bool:
        phone_number = kwargs["phone_number"]
        message = kwargs["message"]

        return self.transport.send_sms(
            phone_number,
            message,
        )