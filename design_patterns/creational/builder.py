from dataclasses import dataclass, field


@dataclass
class Email:
    to: list[str]
    subject: str
    body: str
    cc: list[str] = field(default_factory=list)
    attachments: list[str] = field(default_factory=list)


class EmailBuilder:
    def __init__(self) -> None:
        self._to: list[str] = []
        self._subject = ""
        self._body = ""
        self._cc: list[str] = []
        self._attachments: list[str] = []

    def to(self, address: str) -> "EmailBuilder":
        self._to.append(address)
        return self

    def subject(self, subject: str) -> "EmailBuilder":
        self._subject = subject
        return self

    def body(self, body: str) -> "EmailBuilder":
        self._body = body
        return self

    def cc(self, address: str) -> "EmailBuilder":
        self._cc.append(address)
        return self

    def attach(self, filename: str) -> "EmailBuilder":
        self._attachments.append(filename)
        return self

    def build(self) -> Email:
        if not self._to:
            raise ValueError("email needs at least one recipient")
        if not self._subject:
            raise ValueError("email needs a subject")
        return Email(self._to, self._subject, self._body, self._cc, self._attachments)


if __name__ == "__main__":
    email = (
        EmailBuilder()
        .to("alice@example.com")
        .cc("team@example.com")
        .subject("Weekly report")
        .body("Done.")
        .attach("report.pdf")
        .build()
    )
    print(email)
