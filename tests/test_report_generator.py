
import unittest
import tempfile
import json
from pathlib import Path
from unittest.mock import patch

from utils import report_generator


class TestReportGenerator(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.test_folder = Path(self.temp_dir.name)

        self.report_data = {
            "encryption": "Successful",
            "decryption": "Successful",
            "integrity_verified": True,
            "status": "Secure"
        }

    def tearDown(self):

        self.temp_dir.cleanup()

    def test_report_generation(self):

        with patch.object(
            report_generator,
            "REPORT_FOLDER",
            self.test_folder
        ):

            report_file = report_generator.generate_report(
                self.report_data
            )

        self.assertTrue(report_file.exists())

    def test_report_content(self):

        with patch.object(
            report_generator,
            "REPORT_FOLDER",
            self.test_folder
        ):

            report_file = report_generator.generate_report(
                self.report_data
            )

        with open(report_file, "r", encoding="utf-8") as file:
            report = json.load(file)

        self.assertEqual(
            report["project"],
            "Cloud Security Simulation"
        )

        self.assertEqual(
            report["report_data"]["status"],
            "Secure"
        )

        self.assertTrue(
            report["report_data"]["integrity_verified"]
        )

    def test_report_file_format(self):

        with patch.object(
            report_generator,
            "REPORT_FOLDER",
            self.test_folder
        ):

            report_file = report_generator.generate_report(
                self.report_data
            )

        self.assertEqual(report_file.suffix, ".json")


if __name__ == "__main__":

    print("\nRunning Report Generator Tests...\n")

    unittest.main(verbosity=2)
