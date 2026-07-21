from pathlib import Path
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

class Config:
    APP_NAME = os.getenv("APP_NAME", "JARVIS X")
    VERSION = os.getenv("VERSION", "0.1.0")

    DEFAULT_LANGUAGE = os.getenv("DEFAULT_LANGUAGE", "ta")

    OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

    PROJECT_ROOT = Path(__file__).resolve().parent.parent