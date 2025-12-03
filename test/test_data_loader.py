import unittest
import os
import sys

#to import data_loader.py from parent folder named 'task1'
current_dir = os.path.dirname(__file__)        # .../task1/test
parent_dir = os.path.dirname(current_dir)      # .../task1
sys.path.append(parent_dir)

import data_loader  #imports file data_loader.py from parent folder (task1/data_loader.py)


class TestDataLoader(unittest.TestCase):

    #unit tests for the load_csv function in data_loader.py.

    def test_load_csv_small_file(self):
        #normal case: Load a small real CSV file (sample_dataset.csv).
        #expectation: non-empty list, each row is a dict, with key='location'.
       
        path = os.path.join(parent_dir, "sample_dataset.csv")

        data = data_loader.load_csv(path)

        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)
        self.assertIsInstance(data[0], dict)
        self.assertIn("location", data[0])
        self.assertIn("total_cases", data[0])    # total_cases is an important numeric column in OWID dataset

    def test_load_csv_full_dataset(self):
   
        #Normal case:load the full OWID dataset (owid-covid-latest.csv).
        #expectation: many rows, all dicts.

        path = os.path.join(parent_dir, "owid-covid-latest.csv")
        data = data_loader.load_csv(path)
        self.assertIsInstance(data, list)
   
        self.assertGreater(len(data), 200)      # should be around 200+ rows
        self.assertIsInstance(data[0], dict)

    def test_load_csv_missing_file(self):
   
        #Edge case:file does not exist.
        #so, we choose safe behaviour: return an empty list instead of crashing.

        path = os.path.join(parent_dir, "this_file_does_not_exist.csv")

        data = data_loader.load_csv(path)

        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 0)

    def test_load_csv_empty_file(self):
  
        #edge case: CSV exists but has only a header row (empty.csv).
        #expectation: empty list (no data rows).
   
        path = os.path.join(parent_dir, "empty.csv")

        data = data_loader.load_csv(path)

        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 0)


if __name__ == "__main__":
    unittest.main()
