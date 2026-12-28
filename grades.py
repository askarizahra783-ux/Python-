import csv
num_students = int(input("enter your count students? "))
with open("grades.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    for i in range(num_students):
        name = input("Enter student name: ")
        grade = float(input("Enter student grade: "))

        writer.writerow([name, grade])
print("Student saved successfully!")