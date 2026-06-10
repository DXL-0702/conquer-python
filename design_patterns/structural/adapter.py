class LegacySmsClient:
    def send_text(self, phone_number: str, text: str) -> str:
        return f"legacy sms to {phone_number}: {text}"


class NotificationSender:
    def send(self, recipient: str, message: str) -> str:
        raise NotImplementedError


class SmsAdapter(NotificationSender):
    def __init__(self, client: LegacySmsClient) -> None:
        self.client = client

    def send(self, recipient: str, message: str) -> str:
        return self.client.send_text(recipient, message)


def notify(sender: NotificationSender, recipient: str, message: str) -> str:
    return sender.send(recipient, message)


if __name__ == "__main__":
    print(notify(SmsAdapter(LegacySmsClient()), "+8613800000000", "hello"))
