"""
Configuration File - Phone Analyzer Pro
"""

import os
from pathlib import Path

# API Configuration (Optional)
NUMVERIFY_API_KEY = ""
ABSTRACT_API_KEY = ""
IQS_API_KEY = ""

# General Settings
REQUEST_TIMEOUT = 10
REPORT_FOLDER = "reports"
LOG_FOLDER = "logs"
DATA_FOLDER = "data"

# Create folders
Path(REPORT_FOLDER).mkdir(exist_ok=True)
Path(LOG_FOLDER).mkdir(exist_ok=True)
Path(DATA_FOLDER).mkdir(exist_ok=True)

# HTTP Headers
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

# Logger Configuration
LOGGER_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s | %(levelname)s | %(message)s",
    "date_format": "%Y-%m-%d %H:%M:%S"
}

# Export Formats
EXPORT_FORMATS = {
    "json": True,
    "csv": True,
    "html": True,
    "txt": True
}
