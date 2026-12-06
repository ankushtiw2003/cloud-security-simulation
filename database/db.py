
import sqlite3
from pathlib import Path
from datetime import datetime


# Database location
BASE_DIR = Path(__file__).resolve().parent

DATABASE_PATH = BASE_DIR / "cloud_security.db"


# Connect to database
def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


# Create database table
def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS performance_logs (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT NOT NULL,

            data_size_bytes INTEGER NOT NULL,

            encryption_time REAL NOT NULL,

            decryption_time REAL NOT NULL,

            cpu_usage REAL,

            memory_usage REAL,

            integrity_verified INTEGER NOT NULL
        )
    """)

    connection.commit()

    connection.close()

    print("Database initialized successfully!")


# Save performance results
def save_performance_result(
    data_size_bytes,
    encryption_time,
    decryption_time,
    cpu_usage,
    memory_usage,
    integrity_verified
):

    connection = get_connection()

    cursor = connection.cursor()

    timestamp = datetime.now().isoformat()

    cursor.execute("""
        INSERT INTO performance_logs (
            timestamp,
            data_size_bytes,
            encryption_time,
            decryption_time,
            cpu_usage,
            memory_usage,
            integrity_verified
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        timestamp,
        data_size_bytes,
        encryption_time,
        decryption_time,
        cpu_usage,
        memory_usage,
        int(integrity_verified)
    ))

    connection.commit()

    connection.close()

    print("Performance result saved successfully!")


# Retrieve all performance records
def get_all_results():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM performance_logs
        ORDER BY id DESC
    """)

    results = cursor.fetchall()

    connection.close()

    return results


# Run database initialization
if __name__ == "__main__":

    initialize_database()

    print("Database path:", DATABASE_PATH)
