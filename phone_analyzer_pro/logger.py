"""
logger.py - Application Logger
"""

import logging
from pathlib import Path
from config import LOGGER_CONFIG, LOG_FOLDER


class Logger:
    """Application logger"""

    @staticmethod
    def create(name: str = "PhoneAnalyzer"):
        """Create logger instance"""
        
        Path(LOG_FOLDER).mkdir(exist_ok=True)
        
        logging.basicConfig(
            filename=f"{LOG_FOLDER}/application.log",
            level=LOGGER_CONFIG["level"],
            format=LOGGER_CONFIG["format"],
            datefmt=LOGGER_CONFIG["date_format"],
            encoding="utf-8"
        )
        
        return logging.getLogger(name)

    @staticmethod
    def info(message: str):
        """Log info message"""
        logger = logging.getLogger("PhoneAnalyzer")
        logger.info(message)

    @staticmethod
    def error(message: str):
        """Log error message"""
        logger = logging.getLogger("PhoneAnalyzer")
        logger.error(message)

    @staticmethod
    def warning(message: str):
        """Log warning message"""
        logger = logging.getLogger("PhoneAnalyzer")
        logger.warning(message)
