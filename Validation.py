def validate_age(age_str):
    try:
        age = int(age_str)
        if age < 18 or age > 120:
            raise ValueError("Age must be between 18 and 120.")
        return age
    except ValueError as e:
        print(f"[Age Error]: {e}")
        return None
def validate_email(email):
    if "@" not in email or "." not in email:
        raise ValueError("Email must contain @ and .")
    return email
def validate_national_code(nc):
    if not nc.isdigit() or len(nc) != 10:
        raise ValueError("National code must contain exactly 10 digits.")
    return nc
age = None
while age is None:
    age = validate_age(input("Enter your age: "))
email = None
while email is None:
    try:
        email = validate_email(input("Enter your email: "))
    except ValueError as e:
        print("[Email Error]:", e)
user_nc = None
while user_nc is None:
    try:
        raw_nc = input("Enter your national code: ")
        user_nc = validate_national_code(raw_nc)
    except ValueError as e:
        print("[National Code Error]:", e)
print("Registration completed successfully!")
print("Age:", age)
print("Email:", email)
print("National Code:", user_nc)