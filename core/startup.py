from pathlib import Path

from core.config import Config
from core.constants import LOGS_DIR, MODELS_DIR
from core.logger import app_logger


class StartupManager:
    @staticmethod
    def create_required_directories():
        directories = [
            LOGS_DIR,
            MODELS_DIR,
        ]

        for directory in directories:
            Path(directory).mkdir(parents=True, exist_ok=True)
            app_logger.info(f"Checked directory: {directory}")

    @staticmethod
    def start():
        app_logger.info("=" * 50)
        app_logger.info(f"Starting {Config.APP_NAME}")
        app_logger.info(f"Version: {Config.VERSION}")

        StartupManager.create_required_directories()

        app_logger.success("Startup completed successfully!")
        app_logger.info("=" * 50)