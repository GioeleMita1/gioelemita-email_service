from pydantic import BaseModel, EmailStr
from typing import Literal, Optional

class EmailRequest(BaseModel):
    emailType: Literal["RESERVE", "RETURN"]
    recipientEmail: EmailStr
    nome: Optional[str] = None
    titoloLibro: Optional[str] = None
    data: Optional[str] = None
