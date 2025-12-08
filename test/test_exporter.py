import unittest
import os
import sys
import csv

#to import exporter.py from parent folder named 'task1'
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

import exporter


class TestExporter(unittest.TestCase):
    def setUp(self):
        self.sample_rows = [
            {"location": "India", "total_cases": 100, "total_deaths": 5},
            {"location": "UK", "total_cases": 200, "total_deaths": 20}
        ]
        self.sample_summary = {
            "highest_cases_country": "UK",
            "highest_cases_value": 200,
            "average_cases": 150
        }

    #test for exporting list of records
    def test_export_records_to_csv(self):
        filename = "export_test_records.csv"
        exporter.export_records_to_csv(filename, self.sample_rows)

        self.assertTrue(os.path.exists(filename))

        with open(filename, newline="") as f:
            reader = csv.reader(f)
            rows = list(reader)

        #header + 2 rows
        self.assertEqual(len(rows), 3)
        os.remove(filename)

    #test for exporting summary
    def test_export_summary_to_csv(self):
        filename = "export_test_summary.csv"
        exporter.export_summary_to_csv(filename, self.sample_summary)

        self.assertTrue(os.path.exists(filename))

        with open(filename, newline="") as f:
            reader = csv.reader(f)
            rows = list(reader)

        #header + 1 row
        self.assertEqual(len(rows), 2)
        os.remove(filename)


if __name__ == "__main__":
    unittest.main()
