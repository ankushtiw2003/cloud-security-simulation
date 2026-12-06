# Cloud Security Simulation

A Python-based Cloud Security Simulation project that demonstrates secure file storage, data transfer, encryption, decryption, integrity verification, and performance monitoring.

## Project Overview

This project demonstrates how encryption and integrity verification can help protect data during storage and transfer.

It includes a Flask web application where users can upload files, encrypt them, decrypt them, and download the resulting files.

## Features

- Secure file upload
- File encryption using Fernet
- File decryption
- SHA-256 integrity verification
- Secure data transfer simulation
- Data-at-rest encryption simulation
- Encryption and decryption performance benchmarking
- CPU and memory monitoring
- SQLite database for performance records
- Flask-based web dashboard
- Automated unit testing

## Technologies Used

- Python
- Flask
- SQLite
- Cryptography (Fernet)
- SHA-256
- Psutil
- HTML
- CSS
- JavaScript (where applicable)

## Project Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd cloud-security-simulation
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

For macOS:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install Flask cryptography psutil
```

### 6. Run the application

```bash
python3 app.py
```

### 7. Open the dashboard

Visit:

http://127.0.0.1:5000

## How to Use

1. Open the application in your browser.
2. Upload a supported file.
3. Click the Encrypt File button.
4. Download the encrypted file if required.
5. Click Decrypt File.
6. Download the decrypted file.
7. View the dashboard and performance results.

## Run Tests

Run the complete test suite:

```bash
python3 -m tests.run_all_tests
```

The project currently has 95 automated tests, all passing.

## Project Objectives

- Understand encryption and decryption.
- Demonstrate data security during storage and transfer.
- Verify data integrity using SHA-256.
- Measure encryption and decryption performance.
- Understand basic cloud security concepts.

## Security Note

This is an educational simulation project. It is intended for local demonstration and learning, not as a production cloud storage service.

Encryption keys are stored locally. A production system would require additional key protection, authentication, access controls, secure deployment, and other security measures.

## Author

Developed as an academic Cloud Security Simulation project.