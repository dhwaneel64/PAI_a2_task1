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

#returns country with highest vaccination rate
def get_highest_vaccination_rate(records):
    max_country = None
    max_rate = -1
    for row in records:
        rate = get_vaccination_rate(records, row["location"])
        if rate is not None and rate > max_rate:
            max_rate = rate
            max_country = row["location"]
    return max_country, max_rate


#returns country with lowest vaccination rate
def get_lowest_vaccination_rate(records):
    min_country = None
    min_rate = None
    for row in records:
        rate = get_vaccination_rate(records, row["location"])
        if rate is None:
            continue
        if min_rate is None or rate < min_rate:
            min_rate = rate
            min_country = row["location"]
    return min_country, min_rate

#returns avg vaccination rate
def get_average_vaccination_rate(records):
    total = 0
    count = 0
    for row in records:
        rate = get_vaccination_rate(records, row["location"])
        if rate is not None:
            total += rate
            count += 1
    return total / count


#returns country with highest testing rate
def get_highest_testing_rate(records):
    max_country = None
    max_rate = -1
    for row in records:
        rate = get_testing_rate(records, row["location"])
        if rate is not None and rate > max_rate:
            max_rate = rate
            max_country = row["location"]
    return max_country, max_rate

#returns country with lowest testing rate
def get_lowest_testing_rate(records):
    min_country = None
    min_rate = None
    for row in records:
        rate = get_testing_rate(records, row["location"])
        if rate is None:
            continue
        if min_rate is None or rate < min_rate:
            min_rate = rate
            min_country = row["location"]
    return min_country, min_rate

#returns avg testing rate
def get_average_testing_rate(records):
    total = 0
    count = 0
    for row in records:
        rate = get_testing_rate(records, row["location"])
        if rate is not None:
            total += rate
            count += 1
    return total / count

#returns country with highest CFR
def get_highest_cfr(records):
    max_country = None
    max_val = -1
    for row in records:
        val = get_cfr(records, row["location"])
        if val is not None and val > max_val:
            max_val = val
            max_country = row["location"]
    return max_country, max_val

#returns country with lowest CFR
def get_lowest_cfr(records):
    min_country = None
    min_val = None
    for row in records:
        val = get_cfr(records, row["location"])
        if val is None:
            continue
        if min_val is None or val < min_val:
            min_val = val
            min_country = row["location"]
    return min_country, min_val

#returns avg CFR
def get_average_cfr(records):
    total = 0
    count = 0
    for row in records:
        val = get_cfr(records, row["location"])
        if val is not None:
            total += val
            count += 1
    return total / count

#returns country with highest positivity rate
def get_highest_positivity_rate(records):
    max_country = None
    max_val = -1
    for row in records:
        val = get_positivity_rate(records, row["location"])
        if val is not None and val > max_val:
            max_val = val
            max_country = row["location"]
    return max_country, max_val

#returns country with lowest positivity rate
def get_lowest_positivity_rate(records):
    min_country = None
    min_val = None
    for row in records:
        val = get_positivity_rate(records, row["location"])
        if val is None:
            continue
        if min_val is None or val < min_val:
            min_val = val
            min_country = row["location"]
    return min_country, min_val

#returns avg positivity rate
def get_average_positivity_rate(records):
    total = 0
    count = 0
    for row in records:
        val = get_positivity_rate(records, row["location"])
        if val is not None:
            total += val
            count += 1
    return total / count

#returns totals grouped by continent
def get_continent_totals(records):
    
    result = {}
    for row in records:
        cont = row["continent"]
        if cont not in result:
            result[cont] = {"cases": 0, "deaths": 0}
        result[cont]["cases"] += row.get("total_cases", 0)
        result[cont]["deaths"] += row.get("total_deaths", 0)
    return result

#returns averages for continents (vaccination rate and cfr)
def get_continent_averages(records):
    groups = {}
    for row in records:
        cont = row["continent"]
        if cont not in groups:
            groups[cont] = {"vacc_rates": [], "cfr_vals": []}
        vr = get_vaccination_rate(records, row["location"])
        cfr = get_cfr(records, row["location"])
        if vr is not None:
            groups[cont]["vacc_rates"].append(vr)
        if cfr is not None:
            groups[cont]["cfr_vals"].append(cfr)

    result = {}
    for cont, vals in groups.items():
        avg_vacc = sum(vals["vacc_rates"]) / len(vals["vacc_rates"])
        avg_cfr = sum(vals["cfr_vals"]) / len(vals["cfr_vals"])
        result[cont] = {
            "avg_vaccination_rate": avg_vacc,
            "avg_cfr": avg_cfr
        }
    return result

#return top n rows sorted by total_cases
def top_n_cases(records, n):
    sorted_rows = sorted(records, key=lambda r: r["total_cases"], reverse=True)
    return sorted_rows[:n]

#return bottom n rows sorted by total_cases
def bottom_n_cases(records, n):
    sorted_rows = sorted(records, key=lambda r: r["total_cases"])
    return sorted_rows[:n]

#return top n rows by vaccination rate
def top_n_vaccination_rate(records, n):
    rows = []
    for row in records:
        rate = get_vaccination_rate(records, row["location"])
        if rate is not None:
            rows.append((rate, row))
    sorted_rows = sorted(rows, key=lambda x: x[0], reverse=True)
    return [row for _, row in sorted_rows[:n]]

#return bottom n rows by vaccination rate
def bottom_n_vaccination_rate(records, n):
    rows = []
    for row in records:
        rate = get_vaccination_rate(records, row["location"])
        if rate is not None:
            rows.append((rate, row))
    sorted_rows = sorted(rows, key=lambda x: x[0])
    return [row for _, row in sorted_rows[:n]]

