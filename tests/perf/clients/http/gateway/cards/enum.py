from enum import StrEnum


class CardType(StrEnum):
    UNSPECIFIED = 'UNSPECIFIED'
    VIRTUAL = 'VIRTUAL'
    PHYSICAL = 'PHYSICAL'


class CardStatus(StrEnum):
    UNSPECIFIED = 'UNSPECIFIED'
    ACTIVE = 'ACTIVE'
    FROZEN = 'FROZEN'
    CLOSED = 'CLOSED'
    BLOCKED = 'BLOCKED'


class CardPaymentSystem(StrEnum):
    UNSPECIFIED = 'UNSPECIFIED'
    MASTERCARD = 'MASTERCARD'
    VISA = 'VISA'