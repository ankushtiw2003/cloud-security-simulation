
from cryptography.fernet import Fernet
from pathlib import Path


# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

ENCRYPTED_FOLDER = BASE_DIR / "encrypted_files"

KEY_FOLDER = BASE_DIR / "keys"


# Create folders if they do not exist
ENCRYPTED_FOLDER.mkdir(exist_ok=True)
KEY_FOLDER.mkdir(exist_ok=True)


# Generate encryption key
def generate_key():

    key = Fernet.generate_key()

    return key


# Encrypt file
def encrypt_file(file_path):

    file_path = Path(file_path)

    if not file_path.exists():

        raise FileNotFoundError("Original file not found!")

    # Read original file
    with open(file_path, "rb") as file:

        original_data = file.read()

    # Generate key
    key = generate_key()

    cipher = Fernet(key)

    # Encrypt data
    encrypted_data = cipher.encrypt(original_data)

    # Save encrypted file
    encrypted_path = ENCRYPTED_FOLDER / (
        file_path.name + ".encrypted"
    )

    with open(encrypted_path, "wb") as file:

        file.write(encrypted_data)

    # Save key separately
    key_path = KEY_FOLDER / (
        file_path.name + ".key"
    )

    with open(key_path, "wb") as file:

        file.write(key)

    print("File encrypted successfully!")

    print("Encrypted file:", encrypted_path)

    print("Encryption key:", key_path)

    return encrypted_path, key_path


# Run independently for testing
if __name__ == "__main__":

    test_file = BASE_DIR / "uploads" / "test.txt"

    if test_file.exists():

        encrypt_file(test_file)

    else:

        print("Please place a test.txt file inside uploads folder.")
