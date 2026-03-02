from datetime import date

from tests.perf.clients.http.schema import BaseSchema
from tests.perf.clients.http.gateway.cards.enum import (
    CardPaymentSystem,
    CardStatus,
    CardType
)


class CardSchema(BaseSchema):
    """
    Описание структуры карты.
    """
    id: str
    pin: str
    cvv: str
    type: CardType
    status: CardStatus
    account_id: str
    card_number: str
    card_holder: str
    expiry_date: date
    payment_system: CardPaymentSystem


class IssueVirtualCardRequestSchema(BaseSchema):
    """
    Структура данных для выпуска виртуальной карты.
    """
    user_id: str
    account_id: str


class IssueVirtualCardResponseSchema(BaseSchema):
    """
    Описание структуры ответа выпуска виртуальной карты.
    """
    card: CardSchema


class IssuePhysicalCardRequestSchema(BaseSchema):
    """
    Структура данных для выпуска физической карты.
    """
    user_id: str
    account_id: str


class IssuePhysicalCardResponseSchema(BaseSchema):
    """
    Описание структуры ответа выпуска физической карты.
    """
    card: CardSchema