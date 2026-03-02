from fastapi import APIRouter

from libs.routes import APIRoutes
from services.payments.apps.payments.api.mock import loader
from services.payments.apps.payments.schema.payments import (
    RefundPaymentRequestSchema,
    RefundPaymentResponseSchema,
    CapturePaymentRequestSchema,
    CapturePaymentResponseSchema,
    AuthorizePaymentRequestSchema,
    AuthorizePaymentResponseSchema
)

payments_mock_router = APIRouter(
    prefix=APIRoutes.PAYMENTS,
    tags=[APIRoutes.PAYMENTS.as_tag()]
)


# ============================
# Эндпоинт: /refund-payment
# ============================
@payments_mock_router.post('/refund-payment', response_model=RefundPaymentResponseSchema)
async def refund_payment_view(request: RefundPaymentRequestSchema):
    """
    Обрабатывает запрос возврата платежа.
    Загружает мок из JSON-файла и возвращает как ответ.
    """
    return await loader.load_http_with_timeout(
        "refund_payment/default.json",
        RefundPaymentResponseSchema
    )


# ============================
# Эндпоинт: /capture-payment
# ============================
@payments_mock_router.post('/capture-payment', response_model=CapturePaymentResponseSchema)
async def capture_payment_view(request: CapturePaymentRequestSchema):
    """
    Обрабатывает запрос на подтверждение платежа.
    """
    return await loader.load_http_with_timeout(
        "capture_payment/default.json",
        CapturePaymentResponseSchema
    )


# ============================
# Эндпоинт: /authorize-payment
# ============================
@payments_mock_router.post('/authorize-payment', response_model=AuthorizePaymentResponseSchema)
async def authorize_payment_view(request: AuthorizePaymentRequestSchema):
    """
    Обрабатывает запрос авторизации платежа по карте.
    """
    return await loader.load_http_with_timeout(
        "authorize_payment/default.json",
        AuthorizePaymentResponseSchema
    )
