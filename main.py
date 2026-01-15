from fastapi import FastAPI
from pkg.api.email_controller import router as email_controller


app = FastAPI(
    title="Email Service",
    description="Servizio interno per l'invio di email",
    version="1.0.0"
)

app.include_router(email_controller)