from pathlib import Path

from libs.logger import get_logger
from libs.mock.loader import MockLoader

loader = MockLoader(
    root=Path("./services/payments/data"),
    logger=get_logger("PAYMENTS_SERVICE_MOCK_LOADER")
)
