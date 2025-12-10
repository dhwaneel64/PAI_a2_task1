import matplotlib.pyplot as plt
from filters import (
    is_real_country,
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
        if not is_real_country(row):
            continue
        val = row.get("total_cases")
        if isinstance(val, (int, float)):
            total += val
    return total


#returns (country, value) with highest total_cases
def get_max_cases(records):
    max_row = None
    max_val = None
    for row in records:
        if not is_real_country(row):
            continue
        val = row.get("total_cases")
        if isinstance(val, (int, float)):
            if max_val is None or val > max_val:
                max_val = val
                max_row = row
    return (max_row["location"], max_val) if max_row else (None, None)


#returns (country, value) with lowest total_cases
def get_min_cases(records):
    min_row = None
    min_val = None
    for row in records:
        if not is_real_country(row):
            continue
        val = row.get("total_cases")
        if isinstance(val, (int, float)):
            if min_val is None or val < min_val:
                min_val = val
                min_row = row
    return (min_row["location"], min_val) if min_row else (None, None)


#returns avg total_cases across all rows
def get_average_cases(records):
    total = 0
    count = 0
    for row in records:
        if not is_real_country(row):
            continue
        val = row.get("total_cases")
        if isinstance(val, (int, float)):
            total += val
            count += 1
    return total / count if count > 0 else None


#sum of deaths 
def get_total_deaths(records):
    total = 0
    for row in records:
        if not is_real_country(row):
            continue
        val = row.get("total_deaths")
        if isinstance(val, (int, float)):
            total += val
    return total


#returns (country, value) with highest total_deaths
def get_max_deaths(records):
    max_row = None
    max_val = None
    for row in records:
        if not is_real_country(row):
            continue
        val = row.get("total_deaths")
        if isinstance(val, (int, float)):
            if max_val is None or val > max_val:
                max_val = val
                max_row = row
    return (max_row["location"], max_val) if max_row else (None, None)


#returns (country, value) with lowest total_deaths
def get_min_deaths(records):
    min_row = None
    min_val = None
    for row in records:
        if not is_real_country(row):
            continue
        val = row.get("total_deaths")
        if isinstance(val, (int, float)):
            if min_val is None or val < min_val:
                min_val = val
                min_row = row
    return (min_row["location"], min_val) if min_row else (None, None)


#return avg total_deaths
def get_average_deaths(records):
    total = 0
    count = 0
    for row in records:
        if not is_real_country(row):
            continue
        val = row.get("total_deaths")
        if isinstance(val, (int, float)):
            total += val
            count += 1
    return total / count if count > 0 else None


#returns totals grouped by continent
def get_continent_totals(records):
    result = {}
    for row in records:
        if not is_real_country(row):
            continue
        
        cont = row.get("continent", "")
        if not cont or cont.strip() == "":
            continue
        
        if cont not in result:
            result[cont] = {"cases": 0, "deaths": 0}

        c = row.get("total_cases")
        d = row.get("total_deaths")

        if isinstance(c, (int, float)):
            result[cont]["cases"] += c
        if isinstance(d, (int, float)):
            result[cont]["deaths"] += d

    return result


#clean printable format for the UI
def get_continent_totals_formatted(records):
    totals = get_continent_totals(records)
    lines = []
    for cont, vals in totals.items():
        lines.append(f"{cont} – Cases: {vals['cases']}, Deaths: {vals['deaths']}")
    return "\n".join(lines)


#return top n rows sorted by total_cases
def top_n_cases(records, n):
    real = []
    for r in records:
        if not is_real_country(r):
            continue
        val = r.get("total_cases")
        if isinstance(val, (int, float)):
            real.append(r)
    sorted_rows = sorted(real, key=lambda r: r["total_cases"], reverse=True)
    return sorted_rows[:n]


#return bottom n rows sorted by total_cases
def bottom_n_cases(records, n):
    real = []
    for r in records:
        if not is_real_country(r):
            continue
        val = r.get("total_cases")
        if isinstance(val, (int, float)):
            real.append(r)
    sorted_rows = sorted(real, key=lambda r: r["total_cases"])
    return sorted_rows[:n]


#--- GRAPH FUNCTIONS ---#

#top n countries by cases graph
def plot_top_n_cases(records, n):
    rows = top_n_cases(records, n)
    if len(rows) < 1:
        print("Not enough data for plotting.")
        return

    countries = [r["location"] for r in rows]
    values = [r["total_cases"] for r in rows]

    plt.figure(figsize=(10, 5))
    plt.bar(countries, values)
    plt.xlabel("Country")
    plt.ylabel("Total Cases")
    plt.title(f"Top {n} Countries by Total Cases")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


#bottom n countries by cases graph
def plot_bottom_n_cases(records, n):
    rows = bottom_n_cases(records, n)
    if len(rows) < 1:
        print("Not enough data for plotting.")
        return

    countries = [r["location"] for r in rows]
    values = [r["total_cases"] for r in rows]

    plt.figure(figsize=(10, 5))
    plt.bar(countries, values, color="orange")
    plt.xlabel("Country")
    plt.ylabel("Total Cases")
    plt.title(f"Bottom {n} Countries by Total Cases")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


#cases by continent graph
def plot_cases_by_continent(records):
    totals = get_continent_totals(records)
    continents = list(totals.keys())
    values = [totals[c]["cases"] for c in continents]

    if len(continents) < 1:
        print("Not enough data to plot.")
        return

    plt.figure(figsize=(10, 5))
    plt.bar(continents, values)
    plt.xlabel("Continent")
    plt.ylabel("Total Cases")
    plt.title("Total COVID-19 Cases by Continent")
    plt.tight_layout()
    plt.show()


#deaths by continent graph 
def plot_deaths_by_continent(records):
    totals = get_continent_totals(records)
    continents = list(totals.keys())
    values = [totals[c]["deaths"] for c in continents]

    if len(continents) < 1:
        print("No data available for plotting.")
        return

    plt.figure(figsize=(10, 5))
    plt.bar(continents, values, color="red")
    plt.xlabel("Continent")
    plt.ylabel("Total Deaths")
    plt.title("Total COVID-19 Deaths by Continent")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


#vaccination rate by country graph
def plot_vaccination_rates(records):
    countries = []
    values = []
    for row in records:
        if not is_real_country(row):
            continue
        rate = get_vaccination_rate(records, row["location"])
        if isinstance(rate, (int, float)):
            countries.append(row["location"])
            values.append(rate)

    if len(countries) < 2:
        print("Not enough vaccination data for graph.")
        return

    plt.figure(figsize=(12, 6))
    plt.bar(countries, values, color="green")
    plt.xlabel("Country")
    plt.ylabel("Vaccination Rate (%)")
    plt.title("Vaccination Rate by Country")
    plt.xticks(rotation=70)
    plt.tight_layout()
    plt.show()


#CFR graph
def plot_cfr_by_country(records):
    countries = []
    values = []
    for row in records:
        if not is_real_country(row):
            continue
        cfr = get_cfr(records, row["location"])
        if isinstance(cfr, (int, float)):
            countries.append(row["location"])
            values.append(cfr)

    if len(countries) < 2:
        print("Not enough CFR data for graph.")
        return

    plt.figure(figsize=(12, 6))
    plt.bar(countries, values, color="purple")
    plt.xlabel("Country")
    plt.ylabel("CFR")
    plt.title("Case Fatality Rate by Country")
    plt.xticks(rotation=70)
    plt.tight_layout()
    plt.show()


#case density vs death density scatter plot
def plot_case_vs_death_density(records):
    case_vals = []
    death_vals = []
    labels = []
    for row in records:
        if not is_real_country(row):
            continue
        country = row["location"]
        case_density = get_case_density(records, country)
        death_density = get_death_density(records, country)

        if isinstance(case_density, (int, float)) and isinstance(death_density, (int, float)):
            case_vals.append(case_density)
            death_vals.append(death_density)
            labels.append(country)

    if len(case_vals) < 2:
        print("Not enough density data for graph.")
        return

    plt.figure(figsize=(8, 5))
    plt.scatter(case_vals, death_vals, color="blue")

    for i, label in enumerate(labels):
        plt.annotate(label, (case_vals[i], death_vals[i]))

    plt.xlabel("Case Density (per 100k)")
    plt.ylabel("Death Density (per 100k)")
    plt.title("Case Density vs Death Density")
    plt.tight_layout()
    plt.show()