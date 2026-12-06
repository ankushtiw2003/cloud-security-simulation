# Cloud Security Simulation — Project Documentation

## 1. Introduction

Cloud Security Simulation is a Python-based educational project designed to demonstrate important cloud data security concepts.

The project focuses on protecting data during storage and transfer using encryption, decryption, and integrity verification.

It also includes performance monitoring and a web-based dashboard.

## 2. Objectives

The main objectives are:

- Understand data encryption and decryption.
- Demonstrate secure data storage.
- Demonstrate secure data transfer.
- Verify data integrity using SHA-256.
- Measure encryption and decryption performance.
- Monitor CPU and memory usage.
- Display project information through a web dashboard.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application |
| SQLite | Performance data storage |
| Cryptography | File encryption and decryption |
| Fernet | Authenticated symmetric encryption |
| SHA-256 | Data integrity verification |
| Psutil | CPU and memory monitoring |
| HTML and CSS | Web interface |

## 4. System Architecture

The project is organized into the following main components:

### 4.1 Web Application

The Flask application provides:

- Homepage
- File upload
- File encryption
- File decryption
- File downloads
- Security dashboard
- Performance results page

### 4.2 Encryption Module

The encryption module:

1. Reads the original file.
2. Generates an encryption key.
3. Encrypts the file using Fernet.
4. Saves the encrypted file.
5. Stores the corresponding key separately.

### 4.3 Decryption Module

The decryption module:

1. Reads the encrypted file.
2. Loads its encryption key.
3. Decrypts the file.
4. Saves the recovered file.
5. Calculates its SHA-256 hash.

### 4.4 Data Transfer Simulation

This component demonstrates secure data transfer through encryption and decryption.

It calculates the original and received SHA-256 hashes to check data integrity.

### 4.5 Data-at-Rest Simulation

This component demonstrates encrypted data storage and retrieval.

It encrypts data before storage and decrypts it during retrieval.

### 4.6 Performance Monitoring

The performance components measure encryption and decryption time, CPU usage, and memory usage.

They also support performance analysis across multiple trials.

### 4.7 Database

SQLite stores performance records through the database module.

The dashboard displays the number of saved performance records.

## 5. Security Features

### 5.1 Encryption

Fernet is used for authenticated symmetric encryption.

### 5.2 Decryption

The original data can be recovered using the corresponding encryption key.

### 5.3 Integrity Verification

SHA-256 hashes are calculated to identify whether the original and recovered data match.

### 5.4 File Validation

The application checks supported file extensions before accepting uploads.

### 5.5 Key Management

Encryption keys are generated and stored separately from encrypted files.

**Important:** The current implementation is an educational demonstration. Production systems require stronger key protection and access controls.

## 6. Application Workflow

The file-processing workflow is:

1. User opens the web application.
2. User selects and uploads a file.
3. Application validates the file extension.
4. Encryption module generates a key.
5. Original file is encrypted.
6. User can download the encrypted file.
7. Decryption module uses the corresponding key.
8. Original content is recovered.
9. SHA-256 hash is calculated.
10. User can download the decrypted file.

## 7. Performance Testing

The project includes performance benchmarking for:

- Encryption time
- Decryption time
- CPU usage
- Memory usage
- Original data size
- Encrypted data size
- Data integrity

Performance results can be stored in the SQLite database.

## 8. Testing

The project uses Python's unittest framework.

Run all automated tests using:

```bash
python3 -m tests.run_all_tests
```

Latest verified test results:

| Test Metric | Result |
|---|---:|
| Total tests | 95 |
| Passed | 95 |
| Failed | 0 |
| Errors | 0 |

## 9. Installation and Execution

### Requirements

- Python 3
- Flask
- Cryptography
- Psutil

### Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Start the application

```bash
python3 app.py
```

Open the following address:

http://127.0.0.1:5000

## 10. Limitations

- The application is designed for local educational use.
- Encryption keys are stored locally.
- The project does not currently provide multi-user authentication.
- The dashboard is not a full cloud infrastructure monitoring platform.
- Performance records appear only when results are saved to the database.
- Additional security hardening is required before production deployment.

## 11. Future Enhancements

Possible future improvements include:

- Cloud storage integration.
- User authentication and role management.
- Stronger encryption key protection.
- Automated performance report generation.
- Graphical performance analytics.
- Cloud deployment.
- Audit logs and security event monitoring.

## 12. Conclusion

Cloud Security Simulation demonstrates important principles of data security, including encryption, decryption, secure storage, secure transfer, and integrity verification.

The project also provides performance benchmarking and a Flask-based interface to demonstrate these concepts.

It serves as a practical learning project for understanding the fundamentals of cloud data security.