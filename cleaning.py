def to_int_or_none(value):

    #converts to integer when possible, returns 'None' for missing/invalid values
    if value is None:
        return None
    
    text = str(value).strip()
    if text == "":
        return None
    #if dataset has different marker for missing numeric value such as 'nan'
    if text.lower() == "nan":
        return None

    try:
        #to handle numbers like '10' or '10.0'
        number = float(text)
        return int(number)
    except ValueError:         #used when unable to convert to num
        return None


def clean_row(row):
    #function to clean a single row dictionary from CSV file. 
    #numeric fields are converted to int or 'None'.

    cleaned = row.copy()
    numeric_fields = [
        "total_cases",
        "new_cases",
        "total_deaths",
        "new_deaths",
        "population",
        "total_tests",
        "new_tests",
        "people_vaccinated",
        "people_fully_vaccinated",
        "total_boosters",
        "stringency_index"
    ]

    for field in numeric_fields:
        if field in cleaned:
            cleaned[field] = to_int_or_none(cleaned[field])

    return cleaned


def build_records(rows):

    #applies function clean_row to each row in the list of dictionary and returns a new clean list
    cleaned_list = []

    for row in rows:
        cleaned_row = clean_row(row)
        cleaned_list.append(cleaned_row)

    return cleaned_list