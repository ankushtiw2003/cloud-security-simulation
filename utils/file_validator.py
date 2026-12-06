
from pathlib import Path

# Maximum file size: 16 MB
MAX_FILE_SIZE = 16 * 1024 * 1024

# Allowed file extensions
ALLOWED_EXTENSIONS = {
    "txt",
    "pdf",
    "jpg",
    "jpeg",
    "png",
    "csv",
    "docx"
}


def validate_file(file_path):

    file_path = Path(file_path)

    # Check whether file exists
    if not file_path.exists():
        return False, "File does not exist."

    # Check whether it is a regular file
    if not file_path.is_file():
        return False, "The selected path is not a file."

    # Check file extension
    extension = file_path.suffix.lower().lstrip(".")

    if extension not in ALLOWED_EXTENSIONS:
        return False, "File type is not allowed."

    # Check file size
    file_size = file_path.stat().st_size

    if file_size > MAX_FILE_SIZE:
        return False, "File size exceeds the 16 MB limit."

    return True, "File validation successful!"


if __name__ == "__main__":

    print("=" * 45)
    print("FILE VALIDATION MODULE")
    print("=" * 45)

    print("\nAllowed extensions:")
    print(", ".join(sorted(ALLOWED_EXTENSIONS)))

    print("\nMaximum file size: 16 MB")
    print("\nFile validator loaded successfully!")
