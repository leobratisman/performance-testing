from tests.perf.clients.http.schema import BaseSchema
from tests.perf.clients.http.gateway.cards.schema import CardSchema
from tests.perf.clients.http.gateway.accounts.enum import AccountStatus, AccountType


class AccountSchema(BaseSchema):
    """
    Описание структуры аккаунта.
    """
    id: str
    type: AccountType
    cards: list[CardSchema]
    status: AccountStatus
    balance: float


class GetAccountsQuerySchema(BaseSchema):
    """
    Структура данных для получения списка счетов пользователя.
    """
    user_id: str


class GetAccountsResponseSchema(BaseSchema):
    """
    Описание структуры ответа получения списка счетов.
    """
    accounts: list[AccountSchema]


class OpenDepositAccountRequestSchema(BaseSchema):
    """
    Структура данных для открытия депозитного счета.
    """
    user_id: str


class OpenDepositAccountResponseSchema(BaseSchema):
    """
    Описание структуры ответа открытия депозитного счета.
    """
    account: AccountSchema


class OpenSavingsAccountRequestSchema(BaseSchema):
    """
    Структура данных для открытия сберегательного счета.
    """
    user_id: str


class OpenSavingsAccountResponseSchema(BaseSchema):
    """
    Описание структуры ответа открытия сберегательного счета.
    """
    account: AccountSchema


class OpenDebitCardAccountRequestSchema(BaseSchema):
    """
    Структура данных для открытия дебетового счета.
    """
    user_id: str


class OpenDebitCardAccountResponseSchema(BaseSchema):
    """
    Описание структуры ответа открытия дебетового счета.
    """
    account: AccountSchema


class OpenCreditCardAccountRequestSchema(BaseSchema):
    """
    Структура данных для открытия кредитного счета.
    """
    user_id: str


class OpenCreditCardAccountResponseSchema(BaseSchema):
    """
    Описание структуры ответа открытия кредитного счета.
    """
    account: AccountSchema