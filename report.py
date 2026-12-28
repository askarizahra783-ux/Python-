import csv
from datetime import datetime
total = 0
count = 0
with open("grades.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        if len(row) == 2:
            try:
                total += float(row[1])
                count += 1
            except ValueError:
                continue
if count == 0:
    print("No grades found!")
else:
    average = total / count
    today = datetime.now().strftime("%Y-%m-%d")

    with open("report.txt", "w", encoding="utf-8") as file:
        file.write(f"Date: {today}\n")
        file.write(f"Class Average: {average:.2f}\n")
    print("Report saved successfully!")
    print("Class Average:", average)