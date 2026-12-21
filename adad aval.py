def list_number(numbers):
    mylist = []

    for num in numbers:
        if num > 1:
            is_prime = True

            for i in range(2, num):
                if num % i == 0:
                    is_prime = False
                    break

            if is_prime:
                mylist.append(num)

    return mylist
numbers = [2, 3, 4, 5, 99,41,11]
result = list_number(numbers)
print(result)