import logging

from sqlalchemy.orm import Session

from app.models import Ticket
from app.schemas import TicketCreate

from app.services.classifier import TicketClassifier
from app.services.routing import assign_department
from app.services.notification import NotificationService


logger = logging.getLogger(__name__)


class TicketService:

    def __init__(self):

        self.classifier = TicketClassifier()

        self.notification = NotificationService()


    def create_ticket(
        self,
        db: Session,
        payload: TicketCreate
    ):

        logger.info(
            "Ticket received from %s",
            payload.email
        )

        classification = self.classifier.classify(
            payload.subject,
            payload.description
        )

        department = assign_department(
            classification.category
        )

        acknowledgement = (
            "Your support ticket has been received "
            f"and assigned to the {department} team. "
            f"Priority: {classification.priority.value}."
        )

        ticket = Ticket(

            customer_name=payload.customer_name,

            email=str(payload.email),

            subject=payload.subject,

            description=payload.description,

            category=classification.category.value,

            priority=classification.priority.value,

            summary=classification.summary,

            department=department,

            acknowledgement=acknowledgement
        )

        db.add(ticket)

        db.commit()

        db.refresh(ticket)

        logger.info(
            "Ticket created: id=%s category=%s "
            "priority=%s department=%s",
            ticket.id,
            ticket.category,
            ticket.priority,
            ticket.department
        )

        try:

            self.notification.send_acknowledgement(
                ticket.email,
                ticket.acknowledgement
            )

        except Exception:

            logger.exception(
                "Acknowledgement failed for ticket %s",
                ticket.id
            )

        return ticket


    def get_ticket(
        self,
        db: Session,
        ticket_id: int
    ):

        return (
            db.query(Ticket)
            .filter(Ticket.id == ticket_id)
            .first()
        )


    def list_tickets(
        self,
        db: Session,
        page: int,
        page_size: int
    ):

        query = (
            db.query(Ticket)
            .order_by(Ticket.id.desc())
        )

        total = query.count()

        items = (
            query
            .offset((page - 1) * page_size)
            .limit(page_size)
            .all()
        )

        return total, items
