attempts = 3

while attempts > 0:

    filename = input("Enter the file name: ")

    try:
        with open(filename, "r", encoding="utf-8") as f:
            print(f.read())
            break
    except FileNotFoundError:
        attempts -= 1
        print("File not found.")
        print("Remaining attempts:", attempts)
else:
    print("Access denied. Maximum attempts reached.")