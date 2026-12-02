import csv

with open(r"C:\Users\athar\code\departments.csv", newline="", encoding="utf-8") as csvfile:

    data = csv.reader(csvfile, delimiter=',')

    for row in data:
        print(', '.join(row))

print("CSV file reading completed!")