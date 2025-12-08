import sqlite3

def connect_db(db_path):
    #open sqlite connection
    conn = sqlite3.connect(db_path)
    return conn


def create_table(conn):
    #create covid_data table if it doesnt exist already
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS covid_data (
            location TEXT,
            continent TEXT,
            total_cases INTEGER,
            total_deaths INTEGER,
            people_vaccinated INTEGER,
            total_tests INTEGER,
            new_cases INTEGER,
            new_tests INTEGER,
            population INTEGER,
            stringency_index REAL   
        );
    """)
    conn.commit()


# ----------------------------------------------------------
# INSERT OPERATIONS (Batch 2 - GREEN PHASE)
# ----------------------------------------------------------

def insert_record(conn, record):
    #insert a single cleaned record into covid_data table
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO covid_data (
            location,
            continent,
            total_cases,
            total_deaths,
            people_vaccinated,
            total_tests,
            new_cases,
            new_tests,
            population,
            stringency_index
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
    """, (
        record["location"],
        record["continent"],
        record["total_cases"],
        record["total_deaths"],
        record["people_vaccinated"],
        record["total_tests"],
        record["new_cases"],
        record["new_tests"],
        record["population"],
        record["stringency_index"]
    ))

    conn.commit()

#insert a list of cleaned records
def insert_records(conn, records):
    for r in records:
        insert_record(conn, r)

#fetch all rows from table covid_data and convert to list of dicts
def get_all_records(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM covid_data;")
    rows = cursor.fetchall()

    records = []
    for r in rows:
        records.append({
            "location": r[0],
            "continent": r[1],
            "total_cases": r[2],
            "total_deaths": r[3],
            "people_vaccinated": r[4],
            "total_tests": r[5],
            "new_cases": r[6],
            "new_tests": r[7],
            "population": r[8],
            "stringency_index": r[9],
        })

    return records


#returns single row as dict or None
def get_record_by_country(conn, country):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM covid_data WHERE location = ?;", (country,))
    r = cursor.fetchone()

    if r is None:
        return None

    return {
        "location": r[0],
        "continent": r[1],
        "total_cases": r[2],
        "total_deaths": r[3],
        "people_vaccinated": r[4],
        "total_tests": r[5],
        "new_cases": r[6],
        "new_tests": r[7],
        "population": r[8],
        "stringency_index": r[9],
    }


#returns list of rows from given continent
def get_records_by_continent(conn, continent):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM covid_data WHERE continent = ?;", (continent,))
    rows = cursor.fetchall()

    records = []
    for r in rows:
        records.append({
            "location": r[0],
            "continent": r[1],
            "total_cases": r[2],
            "total_deaths": r[3],
            "people_vaccinated": r[4],
            "total_tests": r[5],
            "new_cases": r[6],
            "new_tests": r[7],
            "population": r[8],
            "stringency_index": r[9],
        })

    return records

#update a specific field for given country
def update_record(conn, country, field, new_value):
    cursor = conn.cursor()

    #to make sure that the field is one of the table columns
    allowed_fields = {
        "location", "continent", "total_cases", "total_deaths",
        "people_vaccinated", "total_tests", "new_cases",
        "new_tests", "population", "stringency_index"
    }

    if field not in allowed_fields:
        return  #ignore invalid fields

    query = f"UPDATE covid_data SET {field} = ? WHERE location = ?;"
    cursor.execute(query, (new_value, country))
    conn.commit()

#delete row with a given country name
def delete_record(conn, country):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM covid_data WHERE location = ?;", (country,))
    conn.commit()