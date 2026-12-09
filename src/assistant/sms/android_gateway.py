
import base64
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from dotenv import load_dotenv

from assistant.sms.base import SMSTransport


load_dotenv()


class AndroidGatewayTransport(SMSTransport):
    """Send SMS through Android SMS Gateway Local Server."""

    def __init__(self) -> None:
        self.base_url = os.getenv("SMS_GATEWAY_URL", "").rstrip("/")
        self.username = os.getenv("SMS_GATEWAY_USERNAME", "")
        self.password = os.getenv("SMS_GATEWAY_PASSWORD", "")

        if not all((self.base_url, self.username, self.password)):
            raise ValueError(
                "SMS Gateway configuration is incomplete. "
                "Check the .env file."
            )

    def send_sms(self, phone_number: str, message: str) -> bool:
        credentials = f"{self.username}:{self.password}".encode("utf-8")
        auth = base64.b64encode(credentials).decode("ascii")

        payload = {
            "phoneNumbers": [phone_number],
            "textMessage": {"text": message},
        }

        request = Request(
            url=f"{self.base_url}/message",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Basic {auth}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        try:
            with urlopen(request, timeout=15) as response:
                return response.status in (200, 201, 202)

        except HTTPError as error:
            raise RuntimeError(
                f"SMS Gateway HTTP error: {error.code}"
            ) from error

        except URLError as error:
            raise RuntimeError(
                f"Cannot connect to SMS Gateway: {error.reason}"
            ) from error
