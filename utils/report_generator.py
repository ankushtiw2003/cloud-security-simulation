
from pathlib import Path
from datetime import datetime
import json

# Main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Reports folder
REPORT_FOLDER = BASE_DIR / "reports"
REPORT_FOLDER.mkdir(parents=True, exist_ok=True)


def generate_report(report_data):

    # Generate report filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_file = REPORT_FOLDER / f"security_report_{timestamp}.json"

    # Prepare report information
    report = {
        "project": "Cloud Security Simulation",
        "generated_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "report_data": report_data
    }

    # Save report as JSON
    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return report_file


if __name__ == "__main__":

    sample_data = {
        "encryption": "Successful",
        "decryption": "Successful",
        "integrity_verified": True,
        "encryption_algorithm": "Fernet",
        "hash_algorithm": "SHA256",
        "status": "Secure"
    }

    generated_file = generate_report(sample_data)

    print("=" * 45)
    print("SECURITY REPORT GENERATOR")
    print("=" * 45)

    print("\nReport generated successfully!")
    print("Report location:", generated_file)
