<<<<<<< HEAD
"""Educational ATM simulation. Do not use real account details or PINs."""


class Account:
    def __init__(self, name, pin, balance=5000.0):
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        self.balance += amount
        self.transactions.append(("Deposit", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self.transactions.append(("Withdrawal", amount))


def main():
    account = Account("Demo User", pin="1234")
    for _ in range(3):
        if input("Enter demo PIN (1234): ") == account.pin:
            break
        print("Incorrect PIN.")
    else:
        print("Too many attempts.")
        return

    while True:
        print("\n1. Balance  2. Deposit  3. Withdraw  4. Mini statement  5. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                print(f"Balance: Rs. {account.balance:.2f}")
            elif choice in ("2", "3"):
                amount = float(input("Amount: Rs. "))
                if choice == "2":
                    account.deposit(amount)
                else:
                    account.withdraw(amount)
                print(f"Updated balance: Rs. {account.balance:.2f}")
            elif choice == "4":
                for action, amount in account.transactions:
                    print(f"{action}: Rs. {amount:.2f}")
                print(f"Balance: Rs. {account.balance:.2f}")
            elif choice == "5":
                break
            else:
                print("Choose a number from 1 to 5.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
=======
"""Educational ATM simulation. Do not use real account details or PINs."""


class Account:
    def __init__(self, name, pin, balance=5000.0):
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        self.balance += amount
        self.transactions.append(("Deposit", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self.transactions.append(("Withdrawal", amount))


def main():
    account = Account("Demo User", pin="1234")
    for _ in range(3):
        if input("Enter demo PIN (1234): ") == account.pin:
            break
        print("Incorrect PIN.")
    else:
        print("Too many attempts.")
        return

    while True:
        print("\n1. Balance  2. Deposit  3. Withdraw  4. Mini statement  5. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                print(f"Balance: Rs. {account.balance:.2f}")
            elif choice in ("2", "3"):
                amount = float(input("Amount: Rs. "))
                if choice == "2":
                    account.deposit(amount)
                else:
                    account.withdraw(amount)
                print(f"Updated balance: Rs. {account.balance:.2f}")
            elif choice == "4":
                for action, amount in account.transactions:
                    print(f"{action}: Rs. {amount:.2f}")
                print(f"Balance: Rs. {account.balance:.2f}")
            elif choice == "5":
                break
            else:
                print("Choose a number from 1 to 5.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
>>>>>>> origin/main
