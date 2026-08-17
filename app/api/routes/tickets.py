from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
    status
)

from sqlalchemy.orm import Session

from app.db import get_db

from app.schemas import (
    TicketCreate,
    TicketListResponse,
    TicketResponse
)

from app.services.ticket_service import (
    TicketService
)


router = APIRouter()

service = TicketService()


@router.post(
    "",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED
)
def create_ticket(
    payload: TicketCreate,
    db: Session = Depends(get_db)
):

    return service.create_ticket(
        db,
        payload
    )


@router.get(
    "",
    response_model=TicketListResponse
)
def list_tickets(

    page: int = Query(
        1,
        ge=1
    ),

    page_size: int = Query(
        10,
        ge=1,
        le=100
    ),

    db: Session = Depends(get_db)
):

    total, items = (
        service.list_tickets(
            db,
            page,
            page_size
        )
    )


    return {

        "total": total,

        "page": page,

        "page_size": page_size,

        "items": items
    }


@router.get(
    "/{ticket_id}",
    response_model=TicketResponse
)
def get_ticket(

    ticket_id: int,

    db: Session = Depends(get_db)
):

    ticket = service.get_ticket(
        db,
        ticket_id
    )


    if not ticket:

        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )


    return ticket