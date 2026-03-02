from pydantic import HttpUrl

from tests.perf.clients.http.schema import BaseSchema


class DocumentSchema(BaseSchema):
    """
    Описание структуры документа.
    """
    url: HttpUrl
    document: str


class GetTariffDocumentResponseSchema(BaseSchema):
    """
    Описание структуры ответа получения документа тарифа.
    """
    tariff: DocumentSchema


class GetContractDocumentResponseSchema(BaseSchema):
    """
    Описание структуры ответа получения документа контракта.
    """
    contract: DocumentSchema