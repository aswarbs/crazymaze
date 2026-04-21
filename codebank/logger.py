"""Enhanced logging configuration for Crazymaze."""
import logging
import datetime
from pathlib import Path
from config import get_config


def setup_logger(name: str = "crazymaze") -> logging.Logger:
    """Setup and configure the application logger."""
    config = get_config()
    
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, config.logging.level))
    
    # Create log directory if it doesn't exist
    log_dir = Path(config.logging.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    
    # File handler
    if config.logging.enable_file_logging:
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        log_file = log_dir / f"crazymaze-{timestamp}.log"
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(getattr(logging, config.logging.level))
        file_handler.setFormatter(logging.Formatter(config.logging.format))
        logger.addHandler(file_handler)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    ))
    logger.addHandler(console_handler)
    
    return logger


# Global logger instance
logger = setup_logger()
