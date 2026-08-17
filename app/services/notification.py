import logging
import smtplib

from email.message import EmailMessage

from app.core.config import settings


logger = logging.getLogger(__name__)


class NotificationService:

    def send_acknowledgement(
        self,
        customer_email: str,
        message: str
    ):

        if settings.email_mode == "smtp":

            self._send_smtp(
                customer_email,
                message
            )

        else:

            logger.info(
                "ACK EMAIL -> %s | %s",
                customer_email,
                message
            )


    def _send_smtp(
        self,
        customer_email: str,
        message: str
    ):

        email = EmailMessage()

        email["Subject"] = (
            "Support Ticket Received"
        )

        email["From"] = settings.email_from

        email["To"] = customer_email

        email.set_content(message)


        with smtplib.SMTP(
            settings.smtp_host,
            settings.smtp_port
        ) as server:

            server.starttls()

            server.login(
                settings.smtp_username,
                settings.smtp_password
            )

            server.send_message(email)
