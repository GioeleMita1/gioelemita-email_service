from email.mime.text import MIMEText
import smtplib
from pkg.config.settings import settings
from pkg.models.email_request import EmailRequest
from pathlib import Path

class EmailService:

    TEMPLATE_DIR = Path(__file__).parent.parent.parent / "templates"

    @staticmethod
    def render_template(request: EmailRequest) -> str:
        if request.emailType == "RESERVE":
            template_file = EmailService.TEMPLATE_DIR / "reserve_email.txt"
        elif request.emailType == "RETURN":
            template_file = EmailService.TEMPLATE_DIR / "return_email.txt"
        else:
            return "Errore: tipo email sconosciuto"

        template_text = template_file.read_text(encoding="utf-8")

        email_text = template_text
        if request.nome:
            email_text = email_text.replace("{{nome}}", request.nome)
        if request.titoloLibro:
            email_text = email_text.replace("{{titoloLibro}}", request.titoloLibro)
        if request.data:
            email_text = email_text.replace("{{data}}", request.data)

        return email_text

    @staticmethod
    def send_email(request: EmailRequest):

        email_content = EmailService.render_template(request)
        
        msg = MIMEText(email_content)
        msg['Subject'] = f"{request.emailType} - Notifica"
        msg['From'] = settings.SENDER_EMAIL
        msg['To'] = request.recipientEmail

        try:
           
            with smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT) as server:
                server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
                server.send_message(msg)


            
            return {"status": "ok", "message": f"Email inviata a {request.recipientEmail}"}

        except Exception as e:
            return {"status": "error", "message": str(e)}