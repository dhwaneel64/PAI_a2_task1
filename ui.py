import data_loader
import cleaning
import filters
import summaries
import exporter
import logger
import dblayer


#shows a clean country summary
def display_country_summary(row):
    if not row:
        print("No data found.")
        return

    #convert None → "Missing"
    def fmt(v):
        return "Missing" if v is None else v

    print("\n----- Country Summary -----")
    print(f"Country: {fmt(row.get('location'))}")
    print(f"Continent: {fmt(row.get('continent'))}")
    print(f"Total Cases: {fmt(row.get('total_cases'))}")
    print(f"Total Deaths: {fmt(row.get('total_deaths'))}")
    print(f"Population: {fmt(row.get('population'))}")
    print(f"People Vaccinated: {fmt(row.get('people_vaccinated'))}")
    print("-----------------------------\n")


#loads and cleans the dataset
def load_clean_data(csv_path):
    rows = data_loader.load_csv(csv_path)
    cleaned = cleaning.build_records(rows)
    return cleaned


#main menu
def main_menu(records):
    while True:
        print("\n------------------ MAIN MENU ------------------")
        print("1. View summaries")
        print("2. Apply filters")
        print("3. CRUD operations")
        print("4. Export data")
        print("5. View logs")
        print("6. Exit")
        print("----------------------------------------------")

        choice = input("Enter choice: ")

        if choice == "1":
            logger.log_action("Opened Summary Menu")
            summary_menu(records)

        elif choice == "2":
            logger.log_action("Opened Filter Menu")
            filter_menu(records)

        elif choice == "3":
            logger.log_action("Opened CRUD Menu")
            crud_menu()

        elif choice == "4":
            logger.log_action("Opened Export Menu")
            export_menu(records)

        elif choice == "5":
            logger.log_action("Viewed logs")
            view_logs()

        elif choice == "6":
            logger.log_action("Exited program")
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


#summary menu
def summary_menu(records):
    while True:
        print("\n------------- SUMMARY MENU -------------")
        print("1. Basic totals")
        print("2. Averages")
        print("3. Highest/Lowest metrics")
        print("4. Top N / Bottom N (with graphs)")
        print("5. Continent summaries (with graphs)")
        print("6. Back")
        print("----------------------------------------")

        choice = input("Enter choice: ")

        #basic totals
        if choice == "1":
            print("Total cases:", summaries.get_total_cases(records))
            print("Total deaths:", summaries.get_total_deaths(records))

        #averages
        elif choice == "2":
            print("Average cases:", summaries.get_average_cases(records))
            print("Average deaths:", summaries.get_average_deaths(records))

        #highest / lowest values
        elif choice == "3":
            print("Highest cases:", summaries.get_max_cases(records))
            print("Lowest cases:", summaries.get_min_cases(records))
            print("Highest deaths:", summaries.get_max_deaths(records))
            print("Lowest deaths:", summaries.get_min_deaths(records))

        #top / bottom N
        elif choice == "4":
            n = int(input("Enter N: "))

            top_list = summaries.top_n_cases(records, n)
            print("\nTop N Countries:")
            for i, row in enumerate(top_list, start=1):
                print(f"{i}. {row['location']} - {row.get('total_cases', 0)}")

            bottom_list = summaries.bottom_n_cases(records, n)
            print("\nBottom N Countries:")
            for i, row in enumerate(bottom_list, start=1):
                print(f"{i}. {row['location']} - {row.get('total_cases', 0)}")

            summaries.plot_top_n_cases(records, n)
            summaries.plot_bottom_n_cases(records, n)

        #continent summaries
        elif choice == "5":
            print("\n----- Continent Totals -----")
            print(summaries.get_continent_totals_formatted(records))

            summaries.plot_cases_by_continent(records)
            summaries.plot_deaths_by_continent(records)

        elif choice == "6":
            return
        else:
            print("Invalid choice.")


#filter menu
def filter_menu(records):
    while True:
        print("\n-------------- FILTER MENU --------------")
        print("1. Filter by country")
        print("2. Rate-based filters")
        print("3. Country metrics")
        print("4. Above/Below comparisons")
        print("5. Back")
        print("------------------------------------------")

        choice = input("Enter choice: ")

        if choice == "1":
            country_filter_menu(records)
        elif choice == "2":
            rate_filter_menu(records)
        elif choice == "3":
            country_metric_menu(records)
        elif choice == "4":
            compare_filter_menu(records)
        elif choice == "5":
            return
        else:
            print("Invalid choice.")


#filter by country
def country_filter_menu(records):
    while True:
        print("\n------ COUNTRY FILTERS ------")
        print("1. Filter by country name")
        print("2. Back")
        print("-----------------------------")

        choice = input("Enter choice: ")

        if choice == "1":
            c = input("Country: ")
            result = filters.filter_by_country(records, c)

            if not result:
                print("No matching country.")
            else:
                display_country_summary(result[0])

        elif choice == "2":
            return
        else:
            print("Invalid choice.")


#rate based filters
def rate_filter_menu(records):
    while True:
        print("\n------ RATE-BASED FILTERS ------")
        print("1. Vaccination rate >= threshold")
        print("2. CFR >= threshold")
        print("3. Back")
        print("--------------------------------")

        choice = input("Enter choice: ")

        if choice == "1":
            t = float(input("Min vaccination rate: "))
            result = filters.filter_by_vaccination_rate(records, t)
            print_result_list(result)

        elif choice == "2":
            t = float(input("Min CFR: "))
            result = filters.filter_by_cfr(records, t)
            print_result_list(result)

        elif choice == "3":
            return
        else:
            print("Invalid choice.")


#country metric menu
def country_metric_menu(records):
    while True:
        print("\n------ COUNTRY METRICS ------")
        print("1. Vaccination rate")
        print("2. CFR")
        print("3. Case density")
        print("4. Death density")
        print("5. Back")
        print("-----------------------------")

        choice = input("Enter choice: ")

        if choice in ["1","2","3","4","5","6"]:
            c = input("Country: ")

            if choice == "1":
                print(filters.get_vaccination_rate(records, c))
            elif choice == "2":
                print(filters.get_cfr(records, c))
            elif choice == "3":
                print(filters.get_case_density(records, c))
            elif choice == "4":
                print(filters.get_death_density(records, c))

        elif choice == "5":
            return
        else:
            print("Invalid choice.")


#above/below filters
def compare_filter_menu(records):
    while True:
        print("\n------ ABOVE / BELOW FILTERS ------")
        print("1. Above vaccination rate")
        print("2. Below vaccination rate")
        print("3. Above CFR")
        print("4. Below CFR")
        print("5. Above case density")
        print("6. Below case density")
        print("7. Above death density")
        print("8. Below death density")
        print("9. Back")
        print("------------------------------------")

        choice = input("Enter choice: ")

        if choice == "1":
            t = float(input("Threshold: "))
            print_result_list(filters.filter_countries_above_vaccination_rate(records, t))

        elif choice == "2":
            t = float(input("Threshold: "))
            print_result_list(filters.filter_countries_below_vaccination_rate(records, t))

        elif choice == "3":
            t = float(input("Threshold: "))
            print_result_list(filters.filter_countries_above_cfr(records, t))

        elif choice == "4":
            t = float(input("Threshold: "))
            print_result_list(filters.filter_countries_below_cfr(records, t))

        elif choice == "5":
            t = float(input("Threshold: "))
            print_result_list(filters.filter_countries_above_case_density(records, t))

        elif choice == "6":
            t = float(input("Threshold: "))
            print_result_list(filters.filter_countries_below_case_density(records, t))

        elif choice == "7":
            t = float(input("Threshold: "))
            print_result_list(filters.filter_countries_above_death_density(records, t))

        elif choice == "8":
            t = float(input("Threshold: "))
            print_result_list(filters.filter_countries_below_death_density(records, t))

        elif choice == "9":
            return
        else:
            print("Invalid choice.")


#prints list of countries cleanly
def print_result_list(rows):
    if not rows:
        print("\nNo matching countries.\n")
        return

    print("\nResults:")
    for i, r in enumerate(rows, start=1):
        name = r.get("location", "Unknown")
        print(f"{i}. {name}")
    print()


#CRUD menu
def crud_menu():
    while True:
        print("\n------------- CRUD MENU -------------")
        print("1. Insert record")
        print("2. Update record")
        print("3. Delete record")
        print("4. Get record by country")
        print("5. Back")
        print("-------------------------------------")

        choice = input("Enter choice: ")

        if choice == "1":
            c = input("Country: ")
            cases = int(input("Total cases: "))

            conn = dblayer.connect_db("covid.db")
            dblayer.insert_record(conn, {"location": c, "total_cases": cases})
            conn.close()

        elif choice == "2":
            c = input("Country: ")
            field = input("Field to update: ")
            val = input("New value: ")

            conn = dblayer.connect_db("covid.db")
            dblayer.update_record(conn, c, field, val)
            conn.close()

        elif choice == "3":
            c = input("Country: ")
            conn = dblayer.connect_db("covid.db")
            dblayer.delete_record(conn, c)
            conn.close()

        elif choice == "4":
            c = input("Country: ")
            conn = dblayer.connect_db("covid.db")
            print(dblayer.get_record_by_country(conn, c))
            conn.close()

        elif choice == "5":
            return

        else:
            print("Invalid choice.")


#export menu
def export_menu(records):
    while True:
        print("\n------------- EXPORT MENU -------------")
        print("1. Export filtered data")
        print("2. Export summary")
        print("3. Back")
        print("----------------------------------------")

        choice = input("Enter choice: ")

        if choice == "1":
            fname = input("Filename: ")
            exporter.export_records_to_csv(fname, records)
            print("Exported records!")

        elif choice == "2":
            fname = input("Filename: ")
            summary = {
                "total_cases": summaries.get_total_cases(records),
                "total_deaths": summaries.get_total_deaths(records)
            }
            exporter.export_summary_to_csv(fname, summary)
            print("Exported summary!")

        elif choice == "3":
            return

        else:
            print("Invalid choice.")


#log viewer
def view_logs():
    logs = logger.read_log()
    for line in logs:
        print(line.strip())