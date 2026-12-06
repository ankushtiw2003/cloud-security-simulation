
def analyze_security(encryption_success, decryption_success, integrity_verified):

    issues = []
    recommendations = []

    # Check encryption
    if not encryption_success:
        issues.append("Encryption failed.")
        recommendations.append(
            "Check the encryption process and encryption key."
        )

    # Check decryption
    if not decryption_success:
        issues.append("Decryption failed.")
        recommendations.append(
            "Verify that the correct encryption key is being used."
        )

    # Check file integrity
    if not integrity_verified:
        issues.append("File integrity verification failed.")
        recommendations.append(
            "Check whether the file was modified or corrupted."
        )

    # Determine security status
    if not issues:
        security_status = "SECURE"
    else:
        security_status = "WARNING"

    return {
        "security_status": security_status,
        "encryption_success": encryption_success,
        "decryption_success": decryption_success,
        "integrity_verified": integrity_verified,
        "issues": issues,
        "recommendations": recommendations
    }


if __name__ == "__main__":

    print("=" * 45)
    print("CLOUD SECURITY ANALYZER")
    print("=" * 45)

    # Sample successful test
    result = analyze_security(
        encryption_success=True,
        decryption_success=True,
        integrity_verified=True
    )

    print("\nSecurity Status:", result["security_status"])

    print("Encryption:", result["encryption_success"])
    print("Decryption:", result["decryption_success"])
    print("Integrity:", result["integrity_verified"])

    print("\nIssues:", result["issues"])
    print("Recommendations:", result["recommendations"])

    print("\nSecurity analysis completed successfully!")
