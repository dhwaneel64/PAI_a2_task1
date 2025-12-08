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

#fetch all rows
def get_all_records(conn):
    return []

#get one row by country name
def get_record_by_country(conn, country):
    return None

#get rows filtered by continent
def get_records_by_continent(conn, continent):
    return []

#update a record's field
def update_record(conn, country, field, new_value):
    return None

#delete a row by country name
def delete_record(conn, country):
    return None
