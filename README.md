# Task 2 — Client Support Ticket Automation & AI Classification System

## Overview

A FastAPI backend that automates customer support ticket processing.

The system receives a ticket, validates it, classifies it, determines priority, assigns a department, stores the result in SQLite, and generates an acknowledgement.

## Workflow

```text
Receive Ticket
      ↓
Validate Request
      ↓
AI / Classification Logic
      ↓
Category + Priority + Summary
      ↓
Department Assignment
      ↓
SQLite Database
      ↓
Acknowledgement
      ↓
API Response
```

## Tech Stack

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- OpenAI API support
- Uvicorn
- Pytest
- HTTPX
- Postman
- Swagger/OpenAPI

## Project Structure

```text
Task-2-Support-Ticket-Automation/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── db.py
│   ├── models.py
│   ├── schemas.py
│   ├── api/
│   │   └── routes/
│   │       └── tickets.py
│   ├── core/
│   │   ├── config.py
│   │   └── logging_config.py
│   └── services/
│       ├── classifier.py
│       ├── notification.py
│       ├── routing.py
│       └── ticket_service.py
├── tests/
├── screenshots/
├── .env.example
├── requirements.txt
├── postman_collection.json
├── README.md
└── .gitignore
```

## Categories

```text
Billing
Technical
Account
Sales
Other
```

## Priorities

```text
Low
Medium
High
Critical
```

## Department Mapping

| Category | Department |
|---|---|
| Billing | Finance |
| Technical | Engineering |
| Account | Customer Success |
| Sales | Sales |
| Other | Support |

## Environment

Create `.env` in the project root:

```env
ENVIRONMENT=development

DATABASE_URL=sqlite:///./tickets.db

OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini

EMAIL_MODE=console

SMTP_HOST=
SMTP_PORT=587
SMTP_USERNAME=
SMTP_PASSWORD=
EMAIL_FROM=support@example.com
```

Do not commit real API keys or passwords.

## Installation

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

## Run

Task 2 uses port `8001` so it can run separately from Task 1.

```powershell
uvicorn app.main:app --reload --port 8001
```

API:

```text
http://127.0.0.1:8001
```

Swagger:

```text
http://127.0.0.1:8001/docs
```

ReDoc:

```text
http://127.0.0.1:8001/redoc
```

## API Endpoints

### Health Check

```http
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

### Create Ticket

```http
POST /tickets
```

Request:

```json
{
  "customer_name": "Rahul Sharma",
  "email": "rahul@example.com",
  "subject": "Payment deducted twice",
  "description": "My account was charged twice for the same order."
}
```

Example result:

```json
{
  "id": 1,
  "customer_name": "Rahul Sharma",
  "email": "rahul@example.com",
  "subject": "Payment deducted twice",
  "description": "My account was charged twice for the same order.",
  "category": "Billing",
  "priority": "High",
  "summary": "Customer reports duplicate payment.",
  "department": "Finance",
  "acknowledgement": "Your support ticket has been received and assigned to the Finance team. Priority: High."
}
```

Expected status:

```text
201 Created
```

### Get All Tickets

```http
GET /tickets
```

Pagination example:

```http
GET /tickets?page=1&page_size=10
```

### Get Ticket by ID

```http
GET /tickets/{ticket_id}
```

Example:

```text
GET /tickets/1
```

## Demonstration Test Cases

### Billing

```json
{
  "customer_name": "Rahul Sharma",
  "email": "rahul@example.com",
  "subject": "Payment deducted twice",
  "description": "My account was charged twice for the same order."
}
```

Expected routing:

```text
Category: Billing
Department: Finance
```

### Technical

```json
{
  "customer_name": "Priya Shah",
  "email": "priya@example.com",
  "subject": "Application crashing",
  "description": "The application crashes whenever I open the reports page."
}
```

Expected routing:

```text
Category: Technical
Department: Engineering
```

### Critical Account

```json
{
  "customer_name": "Vikas Patel",
  "email": "vikas@example.com",
  "subject": "My account has been hacked",
  "description": "Someone has taken over my account, changed my password, and I cannot access my account."
}
```

Expected routing:

```text
Category: Account
Priority: Critical
Department: Customer Success
```

## Notification

For local demonstration:

```env
EMAIL_MODE=console
```

The acknowledgement is logged instead of sending a real external email.

Example:

```text
ACK EMAIL -> rahul@example.com |
Your support ticket has been received and assigned to the Finance team. Priority: High.
```

SMTP support can be configured later through environment variables.

## Postman

Import:

```text
postman_collection.json
```

Recommended collection:

```text
Task 2 - Support Ticket Automation API
├── Health Check
├── Create Billing Ticket
├── Create Technical Ticket
├── Create Account Ticket
├── Create Critical Security Ticket
├── Get All Tickets
├── Get Ticket By ID
├── Pagination
└── Validation Test
```

Base URL:

```text
http://127.0.0.1:8001
```

## Database

The default database is SQLite:

```text
tickets.db
```

SQLAlchemy stores:

- Ticket ID
- Customer information
- Original subject and description
- AI category
- Priority
- Summary
- Assigned department
- Acknowledgement
- Timestamp

## Observability

The application logs:

```text
Ticket received
AI classification result
Department assignment
Database persistence
Acknowledgement result
Errors
```

## Testing

```powershell
pytest -q
```

## Screenshots

Since the assessment submission uses screenshots instead of a video, add:

```text
screenshots/
├── health.png
├── billing-ticket.png
├── technical-ticket.png
├── critical-ticket.png
├── get-all-tickets.png
├── validation.png
└── terminal-logs.png
```

Recommended screenshots should clearly show the request, HTTP status, and response.

## Architecture

```text
                    Client
                      ↓
                  FastAPI
                      ↓
               Pydantic Validation
                      ↓
                 TicketService
                 /     |                      ↓      ↓       ↓
          Classifier  Routing  Notification
                ↓      ↓
             Category  Department
             Priority
                \      /
                 \    /
                SQLAlchemy
                    ↓
                  SQLite
```

## Design Decisions

### Separation of concerns

The project separates:

- API routes
- Request/response schemas
- Database configuration
- Database models
- Classification
- Department routing
- Notifications
- Ticket workflow orchestration

### Configuration

Environment variables are loaded from `.env`.

Secrets must never be committed to GitHub.

### Local email simulation

Console mode allows the entire automation workflow to be demonstrated without requiring an external email provider.

## Future Improvements

- PostgreSQL
- Real email provider such as SendGrid/SMTP
- Background jobs with Celery
- Redis
- Authentication and RBAC
- Admin dashboard
- Ticket status lifecycle
- Confidence scores
- Human review for low-confidence classifications
- Retry queues
- Structured JSON logging
- Monitoring
- Docker
- CI/CD
- Rate limiting
- API versioning

## Security

Never commit:

```text
.env
API keys
SMTP passwords
database credentials
```

Use `.env.example` instead.

## Assessment Deliverables

- Complete source code
- README
- Requirements
- API documentation
- Database model
- Postman collection
- Test suite
- Environment example
- Screenshots demonstrating successful execution

## Author

**Prem Nanda**
