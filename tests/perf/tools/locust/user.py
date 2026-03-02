from locust import User, between

from tests.perf.config import settings


class LocustBaseUser(User):
    """
    Базовый виртуальный пользователь Locust, от которого наследуются все сценарии.
    Содержит общие настройки, которые могут быть переопределены при необходимости.
    """
    host: str = "localhost"
    abstract = True
    wait_time = between(
        settings.locust_user.wait_time_min,
        settings.locust_user.wait_time_max
    )