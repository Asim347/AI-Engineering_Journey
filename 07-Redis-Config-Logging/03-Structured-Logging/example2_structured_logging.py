import logging

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Application events
logging.info("Application started")
logging.debug("Loading job records")
logging.warning("Job database is taking too long")
logging.error("Database connection failed")
logging.critical("Application stopped")