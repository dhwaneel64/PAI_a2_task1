import unittest
import os
import sys

#to import summaries.py from parent folder named 'task1'
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

import summaries
from filters import (
    get_case_density,
    get_death_density,
    get_vaccination_rate,
    get_testing_rate,
    get_cfr,
    get_positivity_rate,
)

class TestSummaries(unittest.TestCase):

    #sample cleaned dataset used for all tests
    def setUp(self):
        self.rows = [
            {
                "location": "India",
                "continent": "Asia",
                "total_cases": 100,
                "total_deaths": 5,
                "people_vaccinated": 50,
                "total_tests": 1000,
                "new_cases": 10,
                "new_tests": 100,
                "population": 100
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
                "population": 200
            },
            {
                "location": "Brazil",
                "continent": "South America",
                "total_cases": 300,
                "total_deaths": 30,
                "people_vaccinated": 10,
                "total_tests": 1500,
                "new_cases": 30,
                "new_tests": 60,
                "population": 150
            }
        ]

    def test_total_cases(self):
        self.assertEqual(summaries.get_total_cases(self.rows), 600)

    def test_max_cases(self):
        country, value = summaries.get_max_cases(self.rows)
        self.assertEqual(country, "Brazil")
        self.assertEqual(value, 300)

    def test_min_cases(self):
        country, value = summaries.get_min_cases(self.rows)
        self.assertEqual(country, "India")
        self.assertEqual(value, 100)

    def test_average_cases(self):
        self.assertAlmostEqual(summaries.get_average_cases(self.rows), 200.0)

    def test_total_deaths(self):
        self.assertEqual(summaries.get_total_deaths(self.rows), 55)

    def test_max_deaths(self):
        country, value = summaries.get_max_deaths(self.rows)
        self.assertEqual(country, "Brazil")
        self.assertEqual(value, 30)

    def test_min_deaths(self):
        country, value = summaries.get_min_deaths(self.rows)
        self.assertEqual(country, "India")
        self.assertEqual(value, 5)

    def test_average_deaths(self):
        self.assertAlmostEqual(summaries.get_average_deaths(self.rows), 55/3)

    def test_highest_vaccination_rate(self):
        country, rate = summaries.get_highest_vaccination_rate(self.rows)
        self.assertEqual(country, "UK")

    def test_lowest_vaccination_rate(self):
        country, rate = summaries.get_lowest_vaccination_rate(self.rows)
        self.assertEqual(country, "Brazil")

    def test_average_vaccination_rate(self):
        avg = summaries.get_average_vaccination_rate(self.rows)
        #rates: India=50%, UK=75%, Brazil=6.66%
        self.assertAlmostEqual(avg, (50 + 75 + (10/150*100)) / 3)

    def test_highest_testing_rate(self):
        country, rate = summaries.get_highest_testing_rate(self.rows)
        self.assertEqual(country, "UK")

    def test_lowest_testing_rate(self):
        country, rate = summaries.get_lowest_testing_rate(self.rows)
        self.assertEqual(country, "India")

    def test_average_testing_rate(self):
        avg = summaries.get_average_testing_rate(self.rows)
        #rates: India=1000000, UK=2500000, Brazil=1000000
        self.assertAlmostEqual(avg, (1000000 + 2500000 + 1000000) / 3)

    def test_highest_cfr(self):
        country, cfr = summaries.get_highest_cfr(self.rows)
        self.assertEqual(country, "UK")  #20/200 = 0.10, same as Brazil but UK appears first

    def test_lowest_cfr(self):
        country, cfr = summaries.get_lowest_cfr(self.rows)
        self.assertEqual(country, "India")  #5/100 = 0.05

    def test_average_cfr(self):
        avg = summaries.get_average_cfr(self.rows)
        #CFR= 0.05, 0.10, 0.10
        self.assertAlmostEqual(avg, (0.05 + 0.10 + 0.10) / 3)

    def test_highest_positivity_rate(self):
        country, rate = summaries.get_highest_positivity_rate(self.rows)
        self.assertEqual(country, "Brazil")  #50%

    def test_lowest_positivity_rate(self):
        country, rate = summaries.get_lowest_positivity_rate(self.rows)
        self.assertEqual(country, "India")  #25%

    def test_average_positivity_rate(self):
        avg = summaries.get_average_positivity_rate(self.rows)
        #India=10%, UK=25%, Brazil=50%
        self.assertAlmostEqual(avg, (10 + 25 + 50) / 3)

    def test_continent_totals(self):
        result = summaries.get_continent_totals(self.rows)
        self.assertEqual(result["Asia"]["cases"], 100)
        self.assertEqual(result["Europe"]["cases"], 200)
        self.assertEqual(result["South America"]["cases"], 300)

    def test_continent_averages(self):
        result = summaries.get_continent_averages(self.rows)
        #asia only has India in here,so vaccination = 50%
        self.assertAlmostEqual(result["Asia"]["avg_vaccination_rate"], 50.0)

    def test_top_n_cases(self):
        result = summaries.top_n_cases(self.rows, 2)
        self.assertEqual(result[0]["location"], "Brazil")
        self.assertEqual(result[1]["location"], "UK")

    def test_bottom_n_cases(self):
        result = summaries.bottom_n_cases(self.rows, 2)
        self.assertEqual(result[0]["location"], "India")
        self.assertEqual(result[1]["location"], "UK")

    def test_top_n_vaccination_rate(self):
        result = summaries.top_n_vaccination_rate(self.rows, 1)
        self.assertEqual(result[0]["location"], "UK")

    def test_bottom_n_vaccination_rate(self):
        result = summaries.bottom_n_vaccination_rate(self.rows, 1)
        self.assertEqual(result[0]["location"], "Brazil")


if __name__ == "__main__":
    unittest.main()
