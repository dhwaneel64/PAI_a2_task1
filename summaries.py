from filters import (
    get_case_density,
    get_death_density,
    get_vaccination_rate,
    get_testing_rate,
    get_cfr,
    get_positivity_rate
)

#sum total_cases for all rows
def get_total_cases(records):
    total = 0
    for row in records:
        total += row.get("total_cases", 0)
    return total


#returns (country, value) with highest total_cases
def get_max_cases(records):
    max_row = None
    max_val = -1
    for row in records:
        val = row.get("total_cases", 0)
        if val > max_val:
            max_val = val
            max_row = row
    return max_row["location"], max_val

#returns (country, value) with lowest total_cases
def get_min_cases(records):
    min_row = None
    min_val = None
    for row in records:
        val = row.get("total_cases", 0)
        if min_val is None or val < min_val:
            min_val = val
            min_row = row
    return min_row["location"], min_val

#returns avg total_cases across all rows
def get_average_cases(records):
    total = get_total_cases(records)
    return total / len(records)

#sum of deaths 
def get_total_deaths(records):
    total = 0
    for row in records:
        total += row.get("total_deaths", 0)
    return total

#returns (country, value) with highest total_deaths
def get_max_deaths(records):
    max_row = None
    max_val = -1
    for row in records:
        val = row.get("total_deaths", 0)
        if val > max_val:
            max_val = val
            max_row = row
    return max_row["location"], max_val

#returns (country, value) with lowest total_deaths
def get_min_deaths(records):
    min_row = None
    min_val = None
    for row in records:
        val = row.get("total_deaths", 0)
        if min_val is None or val < min_val:
            min_val = val
            min_row = row
    return min_row["location"], min_val

#return avg total_deaths
def get_average_deaths(records):
    total = get_total_deaths(records)
    return total / len(records)


def get_highest_vaccination_rate(records):
    return None, 0

def get_lowest_vaccination_rate(records):
    return None, 0

def get_average_vaccination_rate(records):
    return 0

def get_highest_testing_rate(records):
    return None, 0

def get_lowest_testing_rate(records):
    return None, 0

def get_average_testing_rate(records):
    return 0

def get_highest_cfr(records):
    return None, 0

def get_lowest_cfr(records):
    return None, 0

def get_average_cfr(records):
    return 0

def get_highest_positivity_rate(records):
    return None, 0

def get_lowest_positivity_rate(records):
    return None, 0

def get_average_positivity_rate(records):
    return 0

def get_continent_totals(records):
    return {}

def get_continent_averages(records):
    return {}

def top_n_cases(records, n):
    return []

def bottom_n_cases(records, n):
    return []

def top_n_vaccination_rate(records, n):
    return []

def bottom_n_vaccination_rate(records, n):
    return []
