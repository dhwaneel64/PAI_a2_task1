import unittest
import os
import sys


#to import filters.py from parent folder named 'task1'
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

import filters


class TestFilters(unittest.TestCase):

    def setUp(self):
       #sample cleaned dataset used by all test filters for testing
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
                "population": 100,
                "stringency_index": 40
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
                "stringency_index": 60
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
                "population": 150,
                "stringency_index": 30
            }
        ]


    #check country filter returns correct row
    def test_filter_country(self):
        result = filters.filter_by_country(self.rows, "India")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["location"], "India") #India

    #check continent filter returns correct rows
    def test_filter_continent(self):
        result = filters.filter_by_continent(self.rows, "Europe")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["location"], "UK") #UK

    #check stringency threshold works
    def test_filter_stringency(self):
        result = filters.filter_by_stringency(self.rows, 50)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["location"], "UK") #UK

    #check case density threshold
    def test_filter_case_density(self):
        result = filters.filter_by_case_density(self.rows, 150000)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["location"], "Brazil") #Brazil

    #check death density threshold
    def test_filter_death_density(self):
        result = filters.filter_by_death_density(self.rows, 10000)
        self.assertEqual(len(result), 2)  #UK and Brazil

    #check vaccination rate threshold
    def test_filter_vaccination_rate(self):
        result = filters.filter_by_vaccination_rate(self.rows, 60)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["location"], "UK")   #UK

    #check testing rate threshold
    def test_filter_testing_rate(self):
        # UK: highest testing rate
        result = filters.filter_by_testing_rate(self.rows, 2000000)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["location"], "UK")   #UK

    #check case fatality rate (CFR) threshold
    def test_filter_cfr(self):
        #CFR threshold = 0.08 :  UK and Brazil
        result = filters.filter_by_cfr(self.rows, 0.08)
        self.assertEqual(len(result), 2)

    #check positivity rate threshold
    def test_filter_positivity_rate(self):
        #positivity = (new_cases / new_tests) * 100
        #so, positivity for Brazil = (30/60)*100 = 50%
        result = filters.filter_by_positivity_rate(self.rows, 40)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["location"], "Brazil")

    #check country case density value
    def test_get_case_density(self):
        val = filters.get_case_density(self.rows, "Brazil")
        self.assertAlmostEqual(val, 200000)

    #check country death density value
    def test_get_death_density(self):
        val = filters.get_death_density(self.rows, "UK")
        self.assertAlmostEqual(val, 10000)

    #check country vaccination rate value
    def test_get_vaccination_rate(self):
        val = filters.get_vaccination_rate(self.rows, "UK")
        self.assertAlmostEqual(val, 75.0)

    #check country testing rate value
    def test_get_testing_rate(self):
        val = filters.get_testing_rate(self.rows, "UK")
        self.assertAlmostEqual(val, 2500000)

    #check country CFR value
    def test_get_cfr(self):
        val = filters.get_cfr(self.rows, "Brazil")
        self.assertAlmostEqual(val, 0.10)

    #check country positivity rate value
    def test_get_positivity_rate(self):
        val = filters.get_positivity_rate(self.rows, "Brazil")
        self.assertAlmostEqual(val, 50.0)

    #check country's stringency value
    def test_get_stringency(self):
        val = filters.get_stringency(self.rows, "UK")
        self.assertEqual(val, 60)

    #check above case density filter
    def test_filter_countries_above_case_density(self):
        result = filters.filter_countries_above_case_density(self.rows, 120000)
        self.assertEqual(len(result), 1)
    
    #check below case density filter
    def test_filter_countries_below_case_density(self):
        result = filters.filter_countries_below_case_density(self.rows, 120000)
        self.assertEqual(len(result), 2)

    #check above vaccination rate filter
    def test_filter_countries_above_vaccination_rate(self):
        result = filters.filter_countries_above_vaccination_rate(self.rows, 55)
        self.assertEqual(len(result), 1)

    #check below vaccination rate filter
    def test_filter_countries_below_vaccination_rate(self):
        result = filters.filter_countries_below_vaccination_rate(self.rows, 55)
        self.assertEqual(len(result), 2)

    #check above testing rate filter
    def test_filter_countries_above_testing_rate(self):
        result = filters.filter_countries_above_testing_rate(self.rows, 1500000)
        self.assertEqual(len(result), 1)

    #check below testing rate filter
    def test_filter_countries_below_testing_rate(self):
        result = filters.filter_countries_below_testing_rate(self.rows, 1500000)
        self.assertEqual(len(result), 2)

    #check above death density filter
    def test_filter_countries_above_death_density(self):
        result = filters.filter_countries_above_death_density(self.rows, 8000)
        self.assertEqual(len(result), 2)

    #check below death density filter
    def test_filter_countries_below_death_density(self):
        result = filters.filter_countries_below_death_density(self.rows, 8000)
        self.assertEqual(len(result), 1)

    #check above CFR filter
    def test_filter_countries_above_cfr(self):
        result = filters.filter_countries_above_cfr(self.rows, 0.06)
        self.assertEqual(len(result), 2)

    #check below CFR filter
    def test_filter_countries_below_cfr(self):
        result = filters.filter_countries_below_cfr(self.rows, 0.06)
        self.assertEqual(len(result), 1)

    #check above positivity filter
    def test_filter_countries_above_positivity_rate(self):
        result = filters.filter_countries_above_positivity_rate(self.rows, 40)
        self.assertEqual(len(result), 1)

    #check below positivity filter
    def test_filter_countries_below_positivity_rate(self):
        result = filters.filter_countries_below_positivity_rate(self.rows, 40)
        self.assertEqual(len(result), 2)


if __name__ == "__main__":
    unittest.main()
