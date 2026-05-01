"""
Configuration management for Road Crack Detection System
Loads settings from environment variables with sensible defaults
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
MODELS_DIR = PROJECT_ROOT / "models"
OUTPUT_DIR = PROJECT_ROOT / "output"
LOGS_DIR = PROJECT_ROOT / "logs"

# Create directories if they don't exist
MODELS_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Model configuration
MODEL_NAME = os.getenv("MODEL_NAME", "YOLOv8_Small_RDD.pt")
MODEL_PATH = MODELS_DIR / MODEL_NAME
MODEL_URL = os.getenv(
    "MODEL_URL",
    "https://github.com/oracl4/RoadDamageDetection/raw/main/models/YOLOv8_Small_RDD.pt"
)
MODEL_CONFIDENCE_THRESHOLD = float(os.getenv("MODEL_CONFIDENCE_THRESHOLD", "0.5"))

# Crack detection parameters
MIN_CRACK_AREA = int(os.getenv("MIN_CRACK_AREA", "500"))
SEVERITY_THRESHOLD = int(os.getenv("SEVERITY_THRESHOLD", "3000"))
PIXEL_TO_MM = float(os.getenv("PIXEL_TO_MM", "0.2"))

# ESP32 Camera configuration
ESP32_CAMERA_URL = os.getenv("ESP32_CAMERA_URL", "http://192.168.1.100:81/stream")
ESP32_CONTROLLER_IP = os.getenv("ESP32_CONTROLLER_IP", "http://192.168.1.101")
ESP32_TIMEOUT = int(os.getenv("ESP32_TIMEOUT", "3"))

# Telegram configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")
TELEGRAM_ENABLED = bool(TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID)

# Detection configuration
DETECTION_TIMEOUT = int(os.getenv("DETECTION_TIMEOUT", "20"))
FRAME_RESIZE_WIDTH = int(os.getenv("FRAME_RESIZE_WIDTH", "320"))
FRAME_RESIZE_HEIGHT = int(os.getenv("FRAME_RESIZE_HEIGHT", "320"))

# Logging configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = LOGS_DIR / "app.log"

# Application configuration
DEBUG_MODE = os.getenv("DEBUG_MODE", "False").lower() == "true"
MAX_FRAMES_ALERT = int(os.getenv("MAX_FRAMES_ALERT", "5"))
