from .base import SMSTransport


class MockSMSTransport(SMSTransport):
    """Fake SMS transport used for development and testing."""

    def __init__(self) -> None:
        self.sent_messages: list[tuple[str, str]] = []

    def send_sms(self, phone_number: str, message: str) -> bool:
        self.sent_messages.append((phone_number, message))
        return True