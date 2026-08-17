from fastapi import FastAPI

from app.db import Base, engine
from app.models import Ticket

from app.api.routes.tickets import (
    router as tickets_router
)


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="AI Support Ticket Automation API",
    version="1.0.0",
    description=(
        "AI classification, automatic department "
        "assignment, database persistence and "
        "acknowledgement."
    )
)


app.include_router(
    tickets_router,
    prefix="/tickets",
    tags=["Tickets"]
)


@app.get(
    "/health",
    tags=["System"]
)
def health():

    return {
        "status": "ok"
    }
from fastapi import FastAPI

from app.db import Base, engine
from app.models import Ticket

from app.api.routes.tickets import (
    router as tickets_router
)


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="AI Support Ticket Automation API",
    version="1.0.0",
    description=(
        "AI classification, automatic department "
        "assignment, database persistence and "
        "acknowledgement."
    )
)


app.include_router(
    tickets_router,
    prefix="/tickets",
    tags=["Tickets"]
)


@app.get(
    "/health",
    tags=["System"]
)
def health():

    return {
        "status": "ok"
    }