import csv
from datetime import datetime
def write_log(message):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("system_logs.txt", "a", encoding="utf-8") as file:
        file.write(f"[{date}] {message}\n")
def register_user(name, email):
    user_id = int(datetime.now().timestamp())
    with open("registered_users.csv", "a+", newline="", encoding="utf-8") as file:
        file.seek(0, 2)
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(["ID", "Name", "Email"])
        writer.writerow([user_id, name, email])
    write_log(f"New user registered: {email}")
    print("User registered successfully!")
name = input("Enter your name: ")
email = input("Enter your email: ")
register_user(name, email)