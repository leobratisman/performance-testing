from datetime import datetime
from pydantic import HttpUrl, Field

from tests.perf.tools.fakers import fake
from tests.perf.clients.http.schema import BaseSchema
from tests.perf.clients.http.gateway.operations.enum import (
    OperationType,
    OperationStatus
)


class OperationSchema(BaseSchema):
    """
    Описание структуры операции.
    """
    id: str
    type: OperationType
    status: OperationStatus
    amount: float
    card_id: str
    category: str
    created_at: datetime
    account_id: str


class OperationReceiptSchema(BaseSchema):
    """
    Описание структуры чека по операции.
    """
    url: HttpUrl
    document: str


class OperationsSummarySchema(BaseSchema):
    """
    Описание структуры статистики по операциям.
    """
    spent_amount: float
    received_amount: float
    cashback_amount: float


class GetOperationResponseSchema(BaseSchema):
    """
    Описание структуры ответа получения операции.
    """
    operation: OperationSchema


class GetOperationsQuerySchema(BaseSchema):
    """
    Структура query параметров запроса для получения списка операций по счёту.
    """
    account_id: str


class GetOperationsResponseSchema(BaseSchema):
    """
    Описание структуры ответа получения списка операций.
    """
    operations: list[OperationSchema]


class GetOperationsSummaryQuerySchema(BaseSchema):
    """
    Структура query параметров запроса для получения статистики по операциям счёта.
    """
    account_id: str


class GetOperationsSummaryResponseSchema(BaseSchema):
    """
    Описание структуры ответа получения статистики по операциям.
    """
    summary: OperationsSummarySchema


class GetOperationReceiptResponseSchema(BaseSchema):
    """
    Описание структуры ответа получения чека по операции.
    """
    receipt: OperationReceiptSchema


class MakeOperationRequestSchema(BaseSchema):
    """
    Базовая структура тела запроса для создания финансовой операции.
    """
    status: OperationStatus = Field(default_factory=lambda: fake.enum(OperationStatus))
    amount: float = Field(default_factory=fake.amount)
    card_id: str
    account_id: str


class MakeFeeOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции комиссии.
    """
    pass


class MakeFeeOperationResponseSchema(BaseSchema):
    """
    Описание структуры ответа на создание операции комиссии.
    """
    operation: OperationSchema


class MakeTopUpOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции пополнения.
    """
    pass


class MakeTopUpOperationResponseSchema(BaseSchema):
    """
    Описание структуры ответа на создание операции пополнения.
    """
    operation: OperationSchema


class MakeCashbackOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции кэшбэка.
    """
    pass


class MakeCashbackOperationResponseSchema(BaseSchema):
    """
    Описание структуры ответа на создание операции кэшбэка.
    """
    operation: OperationSchema


class MakeTransferOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции перевода.
    """
    pass


class MakeTransferOperationResponseSchema(BaseSchema):
    """
    Описание структуры ответа на создание операции перевода.
    """
    operation: OperationSchema


class MakePurchaseOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции покупки.

    Дополнительное поле:
    - category: категория покупки.
    """
    category: str = Field(default_factory=fake.category)


class MakePurchaseOperationResponseSchema(BaseSchema):
    """
    Описание структуры ответа на создание операции покупки.
    """
    operation: OperationSchema


class MakeBillPaymentOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции оплаты по счёту.
    """
    pass


class MakeBillPaymentOperationResponseSchema(BaseSchema):
    """
    Описание структуры ответа на создание операции оплаты по счёту.
    """
    operation: OperationSchema


class MakeCashWithdrawalOperationRequestSchema(MakeOperationRequestSchema):
    """
    Структура запроса для создания операции снятия наличных.
    """
    pass


class MakeCashWithdrawalOperationResponseSchema(BaseSchema):
    """
    Описание структуры ответа на создание операции снятия наличных.
    """
    operation: OperationSchema