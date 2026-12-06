
import unittest
import sqlite3
import tempfile
from pathlib import Path


class TestSecurityDatabase(unittest.TestCase):

    def setUp(self):

        # Create a temporary database for testing
        self.temp_dir = tempfile.TemporaryDirectory()

        self.database_path = (
            Path(self.temp_dir.name) / "test_security.db"
        )

        # Create database table
        connection = sqlite3.connect(self.database_path)

        connection.execute("""
            CREATE TABLE performance_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT,
                encryption_time REAL,
                decryption_time REAL,
                cpu_usage REAL,
                memory_usage REAL,
                integrity_verified BOOLEAN,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()
        connection.close()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_database_connection(self):

        connection = sqlite3.connect(self.database_path)

        self.assertIsNotNone(connection)

        connection.close()

    def test_save_performance_record(self):

        connection = sqlite3.connect(self.database_path)

        connection.execute("""
            INSERT INTO performance_logs (
                filename,
                encryption_time,
                decryption_time,
                cpu_usage,
                memory_usage,
                integrity_verified
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "test.txt",
            0.25,
            0.20,
            15.5,
            10.2,
            True
        ))

        connection.commit()
        connection.close()

        self.assertTrue(self.database_path.exists())

    def test_retrieve_performance_record(self):

        connection = sqlite3.connect(self.database_path)

        connection.execute("""
            INSERT INTO performance_logs (
                filename,
                encryption_time,
                decryption_time,
                cpu_usage,
                memory_usage,
                integrity_verified
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "test.txt",
            0.25,
            0.20,
            15.5,
            10.2,
            True
        ))

        connection.commit()

        cursor = connection.execute(
            "SELECT * FROM performance_logs"
        )

        records = cursor.fetchall()

        connection.close()

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0][1], "test.txt")

    def test_empty_database(self):

        connection = sqlite3.connect(self.database_path)

        cursor = connection.execute(
            "SELECT COUNT(*) FROM performance_logs"
        )

        count = cursor.fetchone()[0]

        connection.close()

        self.assertEqual(count, 0)


if __name__ == "__main__":

    print("\nRunning Database Tests...\n")

    unittest.main(verbosity=2)
