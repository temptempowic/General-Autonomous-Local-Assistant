from abc import ABC, abstractmethod


class SMSTransport(ABC):
    """Base interface for SMS transport implementations."""

    @abstractmethod
    def send_sms(self, phone_number: str, message: str) -> bool:
        """Send an SMS message."""
        raise NotImplementedError