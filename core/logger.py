from loguru import logger
from core.constants import LOGS_DIR

LOGS_DIR.mkdir(exist_ok=True)

logger.remove()

logger.add(
    LOGS_DIR / "jarvis.log",
    rotation="10 MB",
    retention="7 days",
    level="INFO",
    enqueue=True,
)

logger.add(
    sink=lambda msg: print(msg, end=""),
    level="INFO",
)

app_logger = logger