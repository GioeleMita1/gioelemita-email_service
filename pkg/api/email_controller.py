
from fastapi import APIRouter, status
from pkg.models.email_request import EmailRequest
from pkg.services.email_service import EmailService

router = APIRouter(
    prefix="/api/internal/emails",
    tags=["Emails"]
)

@router.post(
    "/send/v1",
    status_code=status.HTTP_200_OK
)
def send_email(request: EmailRequest):
    result = EmailService.send_email(request)
    return result
