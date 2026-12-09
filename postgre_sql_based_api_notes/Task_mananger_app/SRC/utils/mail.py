from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from typing import List
conf = ConnectionConfig(
    MAIL_USERNAME = "deepshamdharmani@gmail.com",
    MAIL_PASSWORD = "ucpi xlgy ijuf xfku",
    MAIL_FROM = "deepshamdharmani@gmail.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="Deep Dharmani",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)
async def simple_send(emails: List[str]):
    html = """<p>Thanks for registration sir</p> """

    message = MessageSchema(
        subject="Fastapi-Mail module",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return {"msg":"mail has been sent successfully"}