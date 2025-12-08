import unittest
import sqlite3
import os
import sys

#to import dblayer.py from parent folder named 'task1'
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

import dblayer


class TestDBLayer(unittest.TestCase):

    def setUp(self):
        self.conn = sqlite3.connect(":memory:")

        #schema creation tested separately but needed here
        dblayer.create_table(self.conn)

        #sample cleaned rows
        self.sample_rows = [
            {
                "location": "India",
                "continent": "Asia",
                "total_cases": 100,
                "total_deaths": 5,
                "people_vaccinated": 50,
                "total_tests": 1000,
                "new_cases": 10,
                "new_tests": 100,
                "population": 100,
                "stringency_index": 40.0
            },
            {
                "location": "UK",
                "continent": "Europe",
                "total_cases": 200,
                "total_deaths": 20,
                "people_vaccinated": 150,
                "total_tests": 5000,
                "new_cases": 50,
                "new_tests": 200,
                "population": 200,
                "stringency_index": 60.0
            }
        ]


    #db connection and table creation
    def test_connect_db_returns_connection(self):
        conn = dblayer.connect_db(":memory:")
        self.assertIsNotNone(conn)

    def test_create_table(self):
        #verify table exists
        cursor = self.conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='covid_data';")
        result = cursor.fetchone()
        self.assertIsNotNone(result)


    #tests for insert operations
    def test_insert_single_record(self):
        dblayer.insert_record(self.conn, self.sample_rows[0])
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM covid_data;")
        count = cursor.fetchone()[0]
        self.assertEqual(count, 1)

    def test_insert_multiple_records(self):
        dblayer.insert_records(self.conn, self.sample_rows)
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM covid_data;")
        count = cursor.fetchone()[0]
        self.assertEqual(count, 2)


    #tests for read operations
    def test_get_all_records(self):
        dblayer.insert_records(self.conn, self.sample_rows)
        rows = dblayer.get_all_records(self.conn)
        self.assertEqual(len(rows), 2)

    def test_get_record_by_country(self):
        dblayer.insert_records(self.conn, self.sample_rows)
        row = dblayer.get_record_by_country(self.conn, "UK")
        self.assertEqual(row["location"], "UK")
        self.assertEqual(row["total_cases"], 200)

    def test_filter_by_continent(self):
        dblayer.insert_records(self.conn, self.sample_rows)
        europe_rows = dblayer.get_records_by_continent(self.conn, "Europe")
        self.assertEqual(len(europe_rows), 1)
        self.assertEqual(europe_rows[0]["location"], "UK")


    #test for update operation
    def test_update_record(self):
        dblayer.insert_records(self.conn, self.sample_rows)
        dblayer.update_record(self.conn, "India", "total_cases", 999)

        row = dblayer.get_record_by_country(self.conn, "India")
        self.assertEqual(row["total_cases"], 999)

    #tests for delete operation
    def test_delete_record(self):
        dblayer.insert_records(self.conn, self.sample_rows)
        dblayer.delete_record(self.conn, "India")

        rows = dblayer.get_all_records(self.conn)
        #only UK should remain
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["location"], "UK")

if __name__ == "__main__":
    unittest.main()
