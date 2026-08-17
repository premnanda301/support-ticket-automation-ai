import logging
import re

from app.core.config import settings

from app.schemas import (
    AIClassification,
    Category,
    Priority
)


logger = logging.getLogger(__name__)


SYSTEM_PROMPT = """
You are a customer support triage classifier.

Classify the ticket into exactly one category:

Billing
Technical
Account
Sales
Other

Classify priority into exactly one:

Low
Medium
High
Critical

Priority rules:

Critical:
security breach, account takeover, major outage,
major money loss or complete service unavailability.

High:
duplicate charge, failed payment, blocked account,
important feature failure or repeated failure.

Medium:
normal issue that affects the customer but has a workaround.

Low:
informational or minor request.

Return a short factual summary.
Do not invent facts.
"""


class TicketClassifier:

    def __init__(self):

        self.client = None

        if settings.openai_api_key:

            from openai import OpenAI

            self.client = OpenAI(
                api_key=settings.openai_api_key
            )


    def classify(
        self,
        subject: str,
        description: str
    ) -> AIClassification:

        if self.client:

            try:

                response = self.client.responses.parse(

                    model=settings.openai_model,

                    instructions=SYSTEM_PROMPT,

                    input=(
                        f"Subject: {subject}\n"
                        f"Description: {description}"
                    ),

                    text_format=AIClassification
                )

                result = response.output_parsed

                if result:

                    logger.info(
                        "AI classification: "
                        "category=%s priority=%s",
                        result.category.value,
                        result.priority.value
                    )

                    return result

            except Exception:

                logger.exception(
                    "AI failed. "
                    "Using fallback classifier."
                )

        return self._fallback(
            subject,
            description
        )


    def _fallback(
        self,
        subject: str,
        description: str
    ) -> AIClassification:

        text = (
            f"{subject} {description}"
        ).lower()


        if any(
            word in text
            for word in [
                "payment",
                "paid",
                "charge",
                "charged",
                "refund",
                "invoice",
                "billing"
            ]
        ):

            category = Category.BILLING


        elif any(
            word in text
            for word in [
                "password",
                "login",
                "logged in",
                "account",
                "profile",
                "otp"
            ]
        ):

            category = Category.ACCOUNT


        elif any(
            word in text
            for word in [
                "price",
                "pricing",
                "buy",
                "purchase",
                "demo",
                "sales"
            ]
        ):

            category = Category.SALES


        elif any(
            word in text
            for word in [
                "error",
                "bug",
                "crash",
                "down",
                "not working",
                "server",
                "api"
            ]
        ):

            category = Category.TECHNICAL


        else:

            category = Category.OTHER


        if any(
            word in text
            for word in [
                "hacked",
                "breach",
                "stolen",
                "account takeover",
                "security incident"
            ]
        ):

            priority = Priority.CRITICAL


        elif any(
            word in text
            for word in [
                "twice",
                "duplicate",
                "blocked",
                "urgent",
                "failed",
                "cannot access",
                "can't access"
            ]
        ):

            priority = Priority.HIGH


        elif any(
            word in text
            for word in [
                "not working",
                "error",
                "problem",
                "issue"
            ]
        ):

            priority = Priority.MEDIUM


        else:

            priority = Priority.LOW


        summary = re.sub(
            r"\s+",
            " ",
            description
        ).strip()


        if len(summary) > 480:

            summary = (
                summary[:477]
                + "..."
            )


        return AIClassification(

            category=category,

            priority=priority,

            summary=summary
        )