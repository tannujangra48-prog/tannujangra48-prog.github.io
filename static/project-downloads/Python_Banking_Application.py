<<<<<<< HEAD
"""A small in-memory banking menu for Python practice."""


class BankAccount:
    def __init__(self, owner, opening_balance=0.0):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.owner = owner
        self.balance = opening_balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        self.balance += amount
        self.history.append(f"Deposit: Rs. {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self.history.append(f"Withdrawal: Rs. {amount:.2f}")


def main():
    account = BankAccount("Demo User", 2500.0)
    while True:
        print("\n1. Balance  2. Deposit  3. Withdraw  4. History  5. Exit")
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
                print("\n".join(account.history) or "No transactions yet.")
            elif choice == "5":
                break
            else:
                print("Choose a number from 1 to 5.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
=======
"""A small in-memory banking menu for Python practice."""


class BankAccount:
    def __init__(self, owner, opening_balance=0.0):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.owner = owner
        self.balance = opening_balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        self.balance += amount
        self.history.append(f"Deposit: Rs. {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self.history.append(f"Withdrawal: Rs. {amount:.2f}")


def main():
    account = BankAccount("Demo User", 2500.0)
    while True:
        print("\n1. Balance  2. Deposit  3. Withdraw  4. History  5. Exit")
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
                print("\n".join(account.history) or "No transactions yet.")
            elif choice == "5":
                break
            else:
                print("Choose a number from 1 to 5.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
>>>>>>> origin/main
