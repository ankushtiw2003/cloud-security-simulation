
import os
from pathlib import Path


# Main project directory
BASE_DIR = Path(__file__).resolve().parent


# Project information
PROJECT_NAME = "Cloud Security Simulation"
PROJECT_VERSION = "1.0.0"


# Application settings
SECRET_KEY = os.environ.get(
    "SECRET_KEY",
    "local-development-key-change-before-deployment"
)

DEBUG = True
HOST = "127.0.0.1"
PORT = 5000


# File storage directories
UPLOAD_FOLDER = BASE_DIR / "uploads"
ENCRYPTED_FOLDER = BASE_DIR / "encrypted_files"
DECRYPTED_FOLDER = BASE_DIR / "decrypted_files"
KEY_FOLDER = BASE_DIR / "keys"
DATASET_FOLDER = BASE_DIR / "dataset"


# Database settings
DATABASE_FOLDER = BASE_DIR / "database"
DATABASE_PATH = DATABASE_FOLDER / "cloud_security.db"


# File upload settings
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB

ALLOWED_EXTENSIONS = {
    "txt",
    "pdf",
    "jpg",
    "jpeg",
    "png",
    "csv",
    "docx"
}


# Encryption settings
ENCRYPTION_ALGORITHM = "Fernet"
ENCRYPTION_KEY_SIZE = 32  # 32 bytes = 256 bits

HASH_ALGORITHM = "SHA256"


# Create required directories automatically
REQUIRED_DIRECTORIES = [
    UPLOAD_FOLDER,
    ENCRYPTED_FOLDER,
    DECRYPTED_FOLDER,
    KEY_FOLDER,
    DATASET_FOLDER,
    DATABASE_FOLDER
]

for directory in REQUIRED_DIRECTORIES:
    directory.mkdir(parents=True, exist_ok=True)


# Flask configuration class
class Config:

    PROJECT_NAME = PROJECT_NAME
    PROJECT_VERSION = PROJECT_VERSION

    SECRET_KEY = SECRET_KEY

    DEBUG = DEBUG
    HOST = HOST
    PORT = PORT

    UPLOAD_FOLDER = UPLOAD_FOLDER
    ENCRYPTED_FOLDER = ENCRYPTED_FOLDER
    DECRYPTED_FOLDER = DECRYPTED_FOLDER
    KEY_FOLDER = KEY_FOLDER
    DATASET_FOLDER = DATASET_FOLDER

    DATABASE_FOLDER = DATABASE_FOLDER
    DATABASE_PATH = DATABASE_PATH

    MAX_CONTENT_LENGTH = MAX_CONTENT_LENGTH
    ALLOWED_EXTENSIONS = ALLOWED_EXTENSIONS

    ENCRYPTION_ALGORITHM = ENCRYPTION_ALGORITHM
    ENCRYPTION_KEY_SIZE = ENCRYPTION_KEY_SIZE
    HASH_ALGORITHM = HASH_ALGORITHM


# Test configuration
if __name__ == "__main__":

    print("=" * 45)
    print("CLOUD SECURITY SIMULATION CONFIGURATION")
    print("=" * 45)

    print("Project:", PROJECT_NAME)
    print("Version:", PROJECT_VERSION)

    print("Project Directory:", BASE_DIR)

    print("Upload Folder:", UPLOAD_FOLDER)
    print("Encrypted Folder:", ENCRYPTED_FOLDER)
    print("Decrypted Folder:", DECRYPTED_FOLDER)
    print("Key Folder:", KEY_FOLDER)
    print("Dataset Folder:", DATASET_FOLDER)

    print("Database:", DATABASE_PATH)

    print(
        "Maximum Upload Size:",
        MAX_CONTENT_LENGTH // (1024 * 1024),
        "MB"
    )

    print("Encryption:", ENCRYPTION_ALGORITHM)
    print("Hash Algorithm:", HASH_ALGORITHM)

    print("\nConfiguration loaded successfully!")
