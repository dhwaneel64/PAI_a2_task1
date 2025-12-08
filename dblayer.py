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


#insert one record into database
def insert_record(conn, record):
    return None

#insert multiple records
def insert_records(conn, records):
    return None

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
