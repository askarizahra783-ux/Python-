def calculate_overtime(ot_hours):
    return ot_hours * 150000 * 1.4

def calculate_insurance(base_salary):
    return base_salary * 0.07


def calculate_tax(salary):

    if salary <= 10000000:
        return 0

    elif salary <= 20000000:
        return (salary - 10000000) * 0.10

    else:
        return 1000000 + (salary - 20000000) * 0.15


def calculate_net_salary(base_salary, housing, grocery, ot_hours, **kwargs):

    overtime = calculate_overtime(ot_hours)

    gross = base_salary + housing + grocery + overtime

    insurance = calculate_insurance(base_salary)

    tax = calculate_tax(base_salary + housing + grocery)

    net = gross - insurance - tax

    if kwargs.get("is_married", False):
        net = net + 500000

    children = kwargs.get("children", 0)

    net = net + children * 200000

    return net

base_salary = int(input("enter the salary: "))
housing = int(input("enter the Housing:"))
grocery = int(input("enter the grocery:"))
ot_hours = int(input("Enter overtime hours: "))

married = input("Are you married? Yes/No ")

children = int(input("Entering the number of children: "))

result = calculate_net_salary(
    base_salary,
    housing,
    grocery,
    ot_hours,
    is_married=(married == "yes"),
    children=children
)


# نمایش نتیجه
print("حقوق خالص:", result)
