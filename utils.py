import logging
import os
from datetime import datetime

def setup_logger(name="trading_bot", log_file="trading.log", level=logging.INFO):
    """Function to setup as many loggers as you want"""
    
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    # File Handler
    handler = logging.FileHandler(log_file)        
    handler.setFormatter(formatter)
    
    # Console Handler (Optional, maybe we only want logs in file and clean CLI output)
    # console_handler = logging.StreamHandler()
    # console_handler.setFormatter(formatter)

    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.addHandler(handler)
    # logger.addHandler(console_handler)
    
    return logger

# Create the main logger instance
logger = setup_logger()
