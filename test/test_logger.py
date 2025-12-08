import unittest
import os
import sys
from datetime import datetime

#to import logger.py from parent folder named 'task1'
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

import logger
class TestLogger(unittest.TestCase):
    #clean log file before each test
    def setUp(self):
        if os.path.exists("user_log.txt"):
            os.remove("user_log.txt")

    #tests for basic logs
    def test_log_action_creates_file(self):
        logger.log_action("User opened menu")
        self.assertTrue(os.path.exists("user_log.txt"))

    def test_log_action_appends_message(self):
        logger.log_action("Test message 1")
        logger.log_action("Test message 2")

        with open("user_log.txt", "r") as f:
            lines = f.readlines()
        #should have 2 entries
        self.assertEqual(len(lines), 2)

    #view log contents
    def test_read_log(self):
        logger.log_action("Entry A")
        logger.log_action("Entry B")
        logs = logger.read_log()
        self.assertEqual(len(logs), 2)
        self.assertIn("Entry A", logs[0])