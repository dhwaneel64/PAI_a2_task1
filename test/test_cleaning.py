import unittest
import os
import sys

#to import cleaning.py from parent folder named 'task1'
current_dir = os.path.dirname(__file__)        #.../task1/test
parent_dir = os.path.dirname(current_dir)      #.../task1
sys.path.append(parent_dir)

import cleaning  #imports task1/cleaning.py


class TestCleaning(unittest.TestCase):
   #unit tests for functions clean_row() and build_records()

    def test_clean_row_numeric(self):
        #clean_row should convert numeric strings to integers
        raw_row = {
            "location": "India",
            "continent": "Asia",
            "total_cases": "1000",
            "new_cases": "50",
            "total_deaths": "10",
            "new_deaths": "2",
            "population": "100000"
        }

        cleaned = cleaning.clean_row(raw_row)

        #to check string fields are not changed
        self.assertEqual(cleaned["location"], "India")
        self.assertEqual(cleaned["continent"], "Asia")

        #to check numeric fields converted to int
        self.assertEqual(cleaned["total_cases"], 1000)
        self.assertEqual(cleaned["new_cases"], 50)
        self.assertEqual(cleaned["total_deaths"], 10)
        self.assertEqual(cleaned["new_deaths"], 2)
        self.assertEqual(cleaned["population"], 100000)

        self.assertIsInstance(cleaned["total_cases"], int)
        self.assertIsInstance(cleaned["population"], int)

    def test_clean_row_missing(self):
        #clean_row() should convert missing/invalid numeric values to 'None'
        raw_row = {
            "location": "Unknown",
            "continent": "",
            "total_cases": "",
            "new_cases": "   ",
            "total_deaths": None,
            "new_deaths": "NaN",
            "population": "abc"
        }

        cleaned = cleaning.clean_row(raw_row)

        self.assertEqual(cleaned["location"], "Unknown")

        self.assertIsNone(cleaned["total_cases"])
        self.assertIsNone(cleaned["new_cases"])
        self.assertIsNone(cleaned["total_deaths"])
        self.assertIsNone(cleaned["new_deaths"])
        self.assertIsNone(cleaned["population"])

    def test_build_records_length(self):
        #function build_records() should keep the same number of rows
        rows = [
            {"location": "A", "total_cases": "10"},
            {"location": "B", "total_cases": "20"},
            {"location": "C", "total_cases": ""}
        ]

        cleaned_list = cleaning.build_records(rows)

        self.assertEqual(len(cleaned_list), len(rows))

    def test_build_records_apply(self):
        #function build_records() should apply clean_row() to every row
        rows = [
            {
                "location": "X",
                "total_cases": "100",
                "new_cases": "5",
                "total_deaths": "",
                "new_deaths": "NaN",
                "population": "1000"
            }
        ]

        cleaned_list = cleaning.build_records(rows)
        cleaned = cleaned_list[0]

        self.assertEqual(cleaned["total_cases"], 100)
        self.assertEqual(cleaned["new_cases"], 5)
        self.assertIsNone(cleaned["total_deaths"])
        self.assertIsNone(cleaned["new_deaths"])
        self.assertEqual(cleaned["population"], 1000)


if __name__ == "__main__":
    unittest.main()
