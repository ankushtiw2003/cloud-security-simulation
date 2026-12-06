
import hashlib
from pathlib import Path


def calculate_file_hash(file_path):
    """
    Calculate the SHA-256 hash of a file.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def verify_file_integrity(original_file, received_file):
    """
    Compare two files using their SHA-256 hashes.
    """

    original_hash = calculate_file_hash(original_file)
    received_hash = calculate_file_hash(received_file)

    integrity_verified = original_hash == received_hash

    return {
        "original_hash": original_hash,
        "received_hash": received_hash,
        "integrity_verified": integrity_verified
    }


if __name__ == "__main__":

    print("=" * 45)
    print("FILE INTEGRITY VERIFICATION")
    print("=" * 45)

    print("\nThis module checks whether two files")
    print("contain exactly the same data.")

    print("\nIntegrity module loaded successfully!")
