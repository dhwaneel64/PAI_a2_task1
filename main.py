import data_loader
import cleaning
import dblayer
import logger
import ui

CSV_PATH = "owid-covid-latest.csv"
DB_PATH = "covid.db"


def prepare_database(cleaned_records):
    #ensures the database exists, creates table if needed, and loads cleaned records if the table is empty
  
    dblayer.create_table(DB_PATH)   #creates table if not present

    conn = dblayer.connect_db(DB_PATH)

    if len(cleaned_records) > 0:
        for row in cleaned_records:
            country = row.get("location")
            cases = row.get("total_cases", 0)

            if country and cases is not None:
                try:
                    dblayer.insert_record(conn, row)
                except Exception:
                    pass  

    conn.close()


def main():
    #log session start
    logger.log_action("Application started")

    #load raw CSV
    raw_data = data_loader.load_csv(CSV_PATH)

    #clean and structure data
    cleaned_records = cleaning.build_records(raw_data)

    #prepare database
    prepare_database(cleaned_records)

    #launch dashboard UI
    ui.main_menu(cleaned_records)

    #log session close
    logger.log_action("Application ended")


if __name__ == "__main__":
    main()