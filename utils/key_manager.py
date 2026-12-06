
from cryptography.fernet import Fernet
from pathlib import Path

# Main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Key storage directory
KEY_FOLDER = BASE_DIR / "keys"
KEY_FOLDER.mkdir(parents=True, exist_ok=True)


def generate_key(filename="secret.key"):

    key = Fernet.generate_key()

    key_path = KEY_FOLDER / filename

    with open(key_path, "wb") as key_file:
        key_file.write(key)

    return key_path


def load_key(filename="secret.key"):

    key_path = KEY_FOLDER / filename

    if not key_path.exists():
        raise FileNotFoundError(
            f"Encryption key not found: {key_path}"
        )

    with open(key_path, "rb") as key_file:
        key = key_file.read()

    # Validate the key
    Fernet(key)

    return key


if __name__ == "__main__":

    print("=" * 45)
    print("ENCRYPTION KEY MANAGER")
    print("=" * 45)

    key_path = generate_key("test_secret.key")

    print("\nEncryption key generated successfully!")
    print("Key location:", key_path)

    loaded_key = load_key("test_secret.key")

    print("\nEncryption key loaded successfully!")
    print("Key validation: Successful")
