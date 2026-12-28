class BankAccount:

    def __init__(self, acc_num, name, balance):
        self.acc_num = acc_num
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposit: {amount} | Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance!")

        self.balance -= amount
        print(f"Withdraw: {amount} | Balance: {self.balance}")

    def transfer(self, amount, t_acc):
        self.withdraw(amount)
        t_acc.deposit(amount)
        print("Transfer completed successfully.")


acc1 = BankAccount("1001", "zahra", 54000)
acc2 = BankAccount("1002", "sahra", 30000)
acc3 = BankAccount("1003", "kiana", 68000)
print(acc1.name)
print(f"balance is kiana {acc3.balance}")
acc1.transfer(18000, acc2)