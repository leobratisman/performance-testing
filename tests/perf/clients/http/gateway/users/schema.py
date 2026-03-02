from pydantic import EmailStr, Field

from tests.perf.clients.http.schema import BaseSchema
from tests.perf.tools.fakers import fake


class UserSchema(BaseSchema):
    """
    Описание структуры пользователя.
    """
    id: str
    email: EmailStr
    last_name: str
    first_name: str
    middle_name: str
    phone_number: str


class GetUserResponseSchema(BaseSchema):
    """
    Описание структуры ответа получения пользователя.
    """
    user: UserSchema


class CreateUserRequestSchema(BaseSchema):
    """
    Структура данных для создания нового пользователя.
    """
    email: EmailStr = Field(default_factory=fake.email)
    last_name: str = Field(default_factory=fake.last_name)
    first_name: str = Field(default_factory=fake.first_name)
    middle_name: str = Field(default_factory=fake.middle_name)
    phone_number: str = Field(default_factory=fake.phone_number)


class CreateUserResponseSchema(BaseSchema):
    """
    Описание структуры ответа создания пользователя.
    """
    user: UserSchema