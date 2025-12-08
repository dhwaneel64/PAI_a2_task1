import csv

#export a list of dictionary records (filtered or cleaned)
def export_records_to_csv(filename, records):
    if not records:
        return

    #open file for writing
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)

        #header row using dictionary keys
        header = list(records[0].keys())
        writer.writerow(header)

        #write each record row in the same column order
        for r in records:
            writer.writerow([r[k] for k in header])

#export a summary dictionary where each key becomes a column
def export_summary_to_csv(filename, summary_dict):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        
        #header from dictionary keys
        writer.writerow(summary_dict.keys())

        #single row of values
        writer.writerow(summary_dict.values())
