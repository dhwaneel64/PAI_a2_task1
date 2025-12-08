import sqlite3

#return a database connection
def connect_db(db_path):
    return None

#create table schema 
def create_table(conn):
    return None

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
