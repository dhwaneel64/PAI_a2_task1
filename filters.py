
#all filter functions are empty for tests. will implement each func one by one

#returns all rows where location matches the given country
def filter_by_country(records, country):
    result = []
    for row in records:
        #check if this row belongs to the selected country
        if row.get("location") == country:
            result.append(row)
    return result

 #returns all rows that belong to the selected continent
def filter_by_continent(records, continent):
    result = []
    for row in records:
        #check if continent field matches input
        if row.get("continent") == continent:
            result.append(row)
    return result

#returns rows where stringency_index >= threshold(input)
def filter_by_stringency(records, threshold):
    result = []
    for row in records:
        value = row.get("stringency_index")
        #skip rows with missing value
        if value is None:
            continue
        #keep records meeting threshold
        if value >= threshold:
            result.append(row)
    return result

#return rows whose case density >= threshold
def filter_by_case_density(records, threshold):
    result = []
    for row in records:
        cases = row.get("total_cases")
        pop = row.get("population")

        #skip if values missiing
        if cases is None or pop is None or pop == 0:
            continue

        #case density per 100k population
        density = (cases / pop) * 100000

        #add records meeting threshold to result
        if density >= threshold:
            result.append(row)

    return result

#return rows whose death density >= threshold
def filter_by_death_density(records, threshold):
    result = []
    for row in records:
        deaths = row.get("total_deaths")
        pop = row.get("population")

        #skip if values missing or invalid
        if deaths is None or pop is None or pop == 0:
            continue

        #compute deaths per 100k population
        density = (deaths / pop) * 100000

        #add records meeting threshold to result
        if density >= threshold:
            result.append(row)

    return result
#return rows where vaccination rate >= threshold(input)
def filter_by_vaccination_rate(records, threshold):
    result = []
    for row in records:
        vaccinated = row.get("people_vaccinated")
        pop = row.get("population")

        #skip when values are missing or invalid
        if vaccinated is None or pop is None or pop == 0:
            continue

        #calculation of vaccination % of population
        rate = (vaccinated / pop) * 100

        #add records meeting threshold to result
        if rate >= threshold:
            result.append(row)

    return result

#return rows where testing rate >= threshold(input)
def filter_by_testing_rate(records, threshold):
    
    result = []
    for row in records:
        tests = row.get("total_tests")
        pop = row.get("population")

        #skpis when values are missing or invalid
        if tests is None or pop is None or pop == 0:
            continue

        #ccalculates tests per million
        rate = (tests / pop) * 100000

         #adds records meeting threshold to result
        if rate >= threshold:
            result.append(row)

    return result

#return rows where CFR(case fatality rate) (deaths per case) >= threshold(input)
def filter_by_cfr(records, threshold):
    result = []
    for row in records:
        deaths = row.get("total_deaths")
        cases = row.get("total_cases")
        #skips when values are missing or invalid
        if deaths is None or cases is None or cases == 0:
            continue

        #Case Fatality Rate (CFR) formula
        cfr = deaths / cases

        #adds rows meeting the threshold to result
        if cfr >= threshold:
            result.append(row)

    return result

#returns rows where positivity rate(new cases per new tests) >= threshold
def filter_by_positivity_rate(records, threshold):
    result = []
    for row in records:
        new_cases = row.get("new_cases")
        new_tests = row.get("new_tests")
        #skips where values are missing or invalid
        if new_cases is None or new_tests is None or new_tests == 0:
            continue
        #calculating positivity %
        rate = (new_cases / new_tests) * 100
        #adds rows meeting the threshold to result
        if rate >= threshold:
            result.append(row)
    return result

#return case density for the selected country
def get_case_density(records, country):
    for row in records:
        if row.get("location") == country:
            cases = row.get("total_cases")
            pop = row.get("population")
            #check missing or zero population
            if cases is None or pop is None or pop == 0:
                return None
            return (cases / pop) * 100000
    return None

#return death density for the selected country
def get_death_density(records, country):
    for row in records:
        if row.get("location") == country:
            deaths = row.get("total_deaths")
            pop = row.get("population")
            if deaths is None or pop is None or pop == 0:
                return None
            return (deaths / pop) * 100000
    return None

#return vaccination rate for the selected country
def get_vaccination_rate(records, country):
    for row in records:
        if row.get("location") == country:
            vaccinated = row.get("people_vaccinated")
            pop = row.get("population")
            if vaccinated is None or pop is None or pop == 0:
                return None
            return (vaccinated / pop) * 100
    return None

#return testing rate for the selected country
def get_testing_rate(records, country):
    for row in records:
        if row.get("location") == country:
            tests = row.get("total_tests")
            pop = row.get("population")
            if tests is None or pop is None or pop == 0:
                return None
            return (tests / pop) * 100000
    return None

#return cfr for the selected country
def get_cfr(records, country):
    for row in records:
        if row.get("location") == country:
            deaths = row.get("total_deaths")
            cases = row.get("total_cases")
            if deaths is None or cases is None or cases == 0:
                return None
            return deaths / cases
    return None

#return positivity rate for the selected country
def get_positivity_rate(records, country):
    for row in records:
        if row.get("location") == country:
            new_cases = row.get("new_cases")
            new_tests = row.get("new_tests")
            if new_cases is None or new_tests is None or new_tests == 0:
                return None
            return (new_cases / new_tests) * 100
    return None

#return stringency index for the selected country
def get_stringency(records, country):
    for row in records:
        if row.get("location") == country:
            return row.get("stringency_index")
    return None


#returns list of countries with case density above threshold(input)
def filter_countries_above_case_density(records, threshold):
    result = []
    for row in records:
        density = get_case_density(records, row["location"])
        if density is not None and density > threshold:
            result.append(row)
    return result

#returns list of countries with case density below threshold(input)
def filter_countries_below_case_density(records, threshold):
    result = []
    for row in records:
        density = get_case_density(records, row["location"])
        if density is not None and density < threshold:
            result.append(row)
    return result


#returns list of countries with vaccination rate above threshold(input)
def filter_countries_above_vaccination_rate(records, threshold):
    result = []
    for row in records:
        rate = get_vaccination_rate(records, row["location"])
        if rate is not None and rate > threshold:
            result.append(row)
    return result

#returns list of countries with vaccination rate below threshold(input)
def filter_countries_below_vaccination_rate(records, threshold):
    result = []
    for row in records:
        rate = get_vaccination_rate(records, row["location"])
        if rate is not None and rate < threshold:
            result.append(row)
    return result


#returns list of countries with testing rate above threshold(input)
def filter_countries_above_testing_rate(records, threshold):
    result = []
    for row in records:
        rate = get_testing_rate(records, row["location"])
        if rate is not None and rate > threshold:
            result.append(row)
    return result

#returns list of countries with testing rate below threshold(input)
def filter_countries_below_testing_rate(records, threshold):
    result = []
    for row in records:
        rate = get_testing_rate(records, row["location"])
        if rate is not None and rate < threshold:
            result.append(row)
    return result


#returns list of countries with death density above threshold(input)
def filter_countries_above_death_density(records, threshold):
    result = []
    for row in records:
        density = get_death_density(records, row["location"])
        if density is not None and density > threshold:
            result.append(row)
    return result

#returns list of countries with death density below threshold(input)
def filter_countries_below_death_density(records, threshold):
    result = []
    for row in records:
        density = get_death_density(records, row["location"])
        if density is not None and density < threshold:
            result.append(row)
    return result


#returns list of countries with CFR above threshold(input)
def filter_countries_above_cfr(records, threshold):
    result = []
    for row in records:
        value = get_cfr(records, row["location"])
        if value is not None and value > threshold:
            result.append(row)
    return result

#returns list of countries with CFR below threshold(input)
def filter_countries_below_cfr(records, threshold):
    result = []
    for row in records:
        value = get_cfr(records, row["location"])
        if value is not None and value < threshold:
            result.append(row)
    return result


#returns list of countries with positivity rate above threshold(input)
def filter_countries_above_positivity_rate(records, threshold):
    result = []
    for row in records:
        rate = get_positivity_rate(records, row["location"])
        if rate is not None and rate > threshold:
            result.append(row)
    return result

#returns list of countries with positivity rate below threshold(input)
def filter_countries_below_positivity_rate(records, threshold):
    result = []
    for row in records:
        rate = get_positivity_rate(records, row["location"])
        if rate is not None and rate < threshold:
            result.append(row)
    return result