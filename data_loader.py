import csv


#this is a helper function to check whether a row dictionary in CSV file is completely empty 
#input: row(dict) that is one row from scv.DictReader()
#output: true if row is empty, false if its not empty
def is_row_empty(row):
    for value in row.values():
        #treat None or whitespace only strings as 'empty'
        if value is not None and str(value).strip() != "":
            #if found at least one non-empty value, then row is not empty
            return False
    #if no non-empty value found, the row is empty
    return True



#function to load CSV file and return list of row dictionaries
#input: path to CSV file
#output: list of dictionary where wach dictionary represents 1 row of CSV
#if file doesnt exist: return []
#if file exists but only has header row and no values: return []
#skips empty rows
def load_csv(path):
    rows = []

    try:
        with open(path, mode="r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f) #reads first row of CSV as col names(keys) and treats every other row as values of dictionary

            for row in reader:
                #row is a dictionary: {column name (key): value }
                if row is None: #skips if reader returns 'None'
                    continue
                
                #using helper function to skip every empty row
                if is_row_empty(row):
                    continue

                #keeps non-empty rows
                rows.append(row)

    except FileNotFoundError:
        #if file doesn't exist, returns an empty list
        return []

    return rows
