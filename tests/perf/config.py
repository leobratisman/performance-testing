from pydantic_settings import BaseSettings, SettingsConfigDict

from tests.perf.tools.config.grpc import GRPCClientConfig
from tests.perf.tools.config.http import HTTPClientConfig
from tests.perf.tools.config.locust import LocustUserConfig


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        extra="allow",  # Разрешить дополнительные поля (например, неиспользуемые переменные)
        env_file="./tests/perf/.env",
        env_file_encoding="utf-8",
        env_nested_delimiter="."
    )

    locust_user: LocustUserConfig
    gateway_http_client: HTTPClientConfig
    gateway_grpc_client: GRPCClientConfig


settings = Settings()
