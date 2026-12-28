import csv
GRADES_FILE = "grades.csv"
def calculate_average():
    total = 0
    count = 0
    with open(GRADES_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) == 2:
                total += float(row[1])
                count += 1
    if count == 0:
        return None
    return total / count
average = calculate_average()
if average is None:
    print("No student grades found!")
else:
    print("Class Average:", average)