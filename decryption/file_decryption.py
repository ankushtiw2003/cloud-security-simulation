
from cryptography.fernet import Fernet, InvalidToken
from pathlib import Path
import hashlib


# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

DECRYPTED_FOLDER = BASE_DIR / "decrypted_files"

DECRYPTED_FOLDER.mkdir(exist_ok=True)


# Calculate file hash
def calculate_hash(data):

    return hashlib.sha256(data).hexdigest()


# Decrypt file
def decrypt_file(encrypted_file, key_file):

    encrypted_file = Path(encrypted_file)
    key_file = Path(key_file)

    # Check files
    if not encrypted_file.exists():

        raise FileNotFoundError("Encrypted file not found!")

    if not key_file.exists():

        raise FileNotFoundError("Encryption key not found!")

    # Read encrypted data
    with open(encrypted_file, "rb") as file:

        encrypted_data = file.read()

    # Read encryption key
    with open(key_file, "rb") as file:

        key = file.read()

    # Create Fernet cipher
    cipher = Fernet(key)

    # Decrypt data
    try:

        decrypted_data = cipher.decrypt(encrypted_data)

    except InvalidToken:

        raise ValueError(
            "Decryption failed! Invalid encryption key or corrupted file."
        )

    # Remove .encrypted extension
    original_filename = encrypted_file.name

    if original_filename.endswith(".encrypted"):

        original_filename = original_filename[:-10]

    # Save decrypted file
    output_path = DECRYPTED_FOLDER / original_filename

    with open(output_path, "wb") as file:

        file.write(decrypted_data)

    # Calculate integrity hash
    decrypted_hash = calculate_hash(decrypted_data)

    print("File decrypted successfully!")

    print("Decrypted file:", output_path)

    print("SHA256 Hash:", decrypted_hash)

    return output_path, decrypted_hash


# Run independently
if __name__ == "__main__":

    encrypted_path = BASE_DIR / "encrypted_files" / "test.txt.encrypted"

    key_path = BASE_DIR / "keys" / "test.txt.key"

    if encrypted_path.exists() and key_path.exists():

        decrypt_file(encrypted_path, key_path)

    else:

        print("Encrypted file or key not found!")

        print("Run file_encryption.py first.")
