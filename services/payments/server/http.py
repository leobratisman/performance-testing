import uvicorn
from fastapi import FastAPI

from services.payments.apps.payments.api.http import payments_mock_router

app = FastAPI(title="payments-mock-service")

app.include_router(payments_mock_router)

if __name__ == "__main__":
    uvicorn.run(
        app="services.payments.server.http:app",
        host="0.0.0.0",
        port=8007,
        workers=3
    )

