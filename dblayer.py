import sqlite3

def connect_db(db_path):
    #open sqlite connection
    conn = sqlite3.connect(db_path)
    return conn


def create_table(db_path):
    conn = sqlite3.connect(db_path)  
    cursor = conn.cursor()         

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS covid_data (
            location TEXT PRIMARY KEY,
            total_cases INTEGER,
            total_deaths INTEGER,
            population INTEGER,
            people_vaccinated INTEGER,
            total_tests INTEGER,
            new_cases INTEGER,
            new_tests INTEGER,
            stringency_index REAL
        );
    """)

    conn.commit()
    conn.close()


def insert_record(conn, record):
    #insert a single cleaned record into covid_data table
    cursor = conn.cursor()

    #safe extraction of fields to avoid KeyError
    safe = {
        "location": record.get("location"),
        "total_cases": record.get("total_cases"),
        "total_deaths": record.get("total_deaths"),
        "population": record.get("population"),
        "people_vaccinated": record.get("people_vaccinated"),
        "total_tests": record.get("total_tests"),
        "new_cases": record.get("new_cases"),
        "new_tests": record.get("new_tests"),
        "stringency_index": record.get("stringency_index")
    }

    cursor.execute("""
        INSERT OR REPLACE INTO covid_data (
            location,
            total_cases,
            total_deaths,
            population,
            people_vaccinated,
            total_tests,
            new_cases,
            new_tests,
            stringency_index
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
    """, tuple(safe.values()))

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
            "total_cases": r[1],
            "total_deaths": r[2],
            "population": r[3],
            "people_vaccinated": r[4],
            "total_tests": r[5],
            "new_cases": r[6],
            "new_tests": r[7],
            "stringency_index": r[8],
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
        "total_cases": r[1],
        "total_deaths": r[2],
        "population": r[3],
        "people_vaccinated": r[4],
        "total_tests": r[5],
        "new_cases": r[6],
        "new_tests": r[7],
        "stringency_index": r[8],
    }


#returns list of rows from given continent (NO continent column → remove)
def get_records_by_continent(conn, continent):
    # no continent column exists → return empty list always
    return []


#update a specific field for given country
def update_record(conn, country, field, new_value):
    cursor = conn.cursor()

    #to make sure that the field is one of the table columns
    allowed_fields = {
        "total_cases", "total_deaths",
        "population", "people_vaccinated",
        "total_tests", "new_cases",
        "new_tests", "stringency_index"
    }

    if field not in allowed_fields:
        print("Invalid field.")
        return

    #attempt numeric conversion if possible
    try:
        if new_value.strip() == "":
            new_value = None
        else:
            new_value = int(new_value)
    except:
        pass  #keep as string or None

    query = f"UPDATE covid_data SET {field} = ? WHERE location = ?;"
    cursor.execute(query, (new_value, country))
    conn.commit()


#delete row with a given country name
def delete_record(conn, country):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM covid_data WHERE location = ?;", (country,))
    conn.commit()