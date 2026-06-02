import base64
from email.mime.text import MIMEText


def create_message(to, subject, body):

    message = MIMEText(body)

    message["to"] = to
    message["subject"] = subject

    raw = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    return {"raw": raw}

def send_message(service, to, subject, body):

    message = create_message(
        to,
        subject,
        body
    )

    sent_message = (
        service.users()
        .messages()
        .send(
            userId="me",
            body=message
        )
        .execute()
    )

    return sent_message