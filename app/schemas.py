from datetime import datetime
from enum import Enum

from pydantic import BaseModel, EmailStr, Field


class Category(str, Enum):
    BILLING = "Billing"
    TECHNICAL = "Technical"
    ACCOUNT = "Account"
    SALES = "Sales"
    OTHER = "Other"


class Priority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class TicketCreate(BaseModel):
    customer_name: str = Field(
        ...,
        min_length=2,
        max_length=120
    )

    email: EmailStr

    subject: str = Field(
        ...,
        min_length=3,
        max_length=255
    )

    description: str = Field(
        ...,
        min_length=5,
        max_length=10000
    )


class AIClassification(BaseModel):
    category: Category
    priority: Priority

    summary: str = Field(
        ...,
        min_length=5,
        max_length=500
    )


class TicketResponse(BaseModel):
    id: int
    customer_name: str
    email: EmailStr
    subject: str
    description: str
    category: Category
    priority: Priority
    summary: str
    department: str
    acknowledgement: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }


class TicketListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: list[TicketResponse]