import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

# Log messages
logging.debug("This is a debug message")
logging.info("Application started")
logging.warning("Something might be wrong")
logging.error("Something went wrong")
logging.critical("Application crashed")