# Import the csv package to access DictReader
import csv

rows = []
open_requests = 0
complaint_type_obj = {}
borough = {}


with open('nyc_311_requests.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['resolution_status'] == 'Open':
            open_requests += 1

        if row['complaint_type'] in complaint_type_obj:
            complaint_type_obj[row['complaint_type']] +=  1
        else:
            complaint_type_obj[row['complaint_type']] =  1

        if row['borough'] in borough:
            borough[row['borough']] +=  1
        else:
            borough[row['borough']] =  1
            
        # rows.append(row)

    

meaning_of_life = 42

with open('output.txt', 'w') as f:
    f.write(f"Open requests: {open_requests}\n") 
    f.write(f"\nMost common complaint type: {max(complaint_type_obj, key=complaint_type_obj.get)} ({max(complaint_type_obj.values())} requests)\n")
    f.write(f"\nRequests per borough:\n") 
    sorted = dict(sorted(borough.items()))
    for key, value in sorted.items():
        f.write(f"- {key}: {value}\n")

print("Output saved to output.txt")