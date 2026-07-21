from pathlib import Path

APP_NAME = "JARVIS X"
VERSION = "0.1.0"

PROJECT_ROOT = Path(__file__).resolve().parent.parent

LOGS_DIR = PROJECT_ROOT / "logs"
MODELS_DIR = PROJECT_ROOT / "models"
CONFIG_DIR = PROJECT_ROOT / "config"

DEFAULT_LOG_LEVEL = "INFO"