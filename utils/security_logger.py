
import logging
from pathlib import Path

# Get the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Create logs folder
LOG_FOLDER = BASE_DIR / "logs"
LOG_FOLDER.mkdir(parents=True, exist_ok=True)

# Log file location
LOG_FILE = LOG_FOLDER / "security.log"

# Configure logging
logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Create logger
security_logger = logging.getLogger("CloudSecurity")


def log_encryption(message):
    security_logger.info("ENCRYPTION: %s", message)


def log_decryption(message):
    security_logger.info("DECRYPTION: %s", message)


def log_integrity(message):
    security_logger.info("INTEGRITY: %s", message)


def log_error(message):
    security_logger.error("ERROR: %s", message)


def log_security_event(message):
    security_logger.info("SECURITY EVENT: %s", message)


if __name__ == "__main__":

    log_encryption("Test encryption event")
    log_decryption("Test decryption event")
    log_integrity("Test integrity verification")
    log_security_event("Security logger tested successfully")

    print("Security logger initialized successfully!")
    print("Log file:", LOG_FILE)
