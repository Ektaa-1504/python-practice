# csv.reader()
# Reads a CSV file 
# Returns each row as a list

import csv

with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# csv.writer()
# Writes data to CSV file and overwrite existing data
# Takes a list as input and writes it as a row in the CSV file
# Used with writerow() / writerows()

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age"])

rows = [
    ["Ekta", 20],
    ["Aman", 21]
]

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

