class BankAccount:
    def __init__(self, owner: str, opening_balance: float = 0.0):
        self.owner = owner
        self._balance = max(0.0, opening_balance)

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            return False
        self._balance += amount
        return True

    def withdraw(self, amount: float) -> bool:
        if amount <= 0 or amount > self._balance:
            return False
        self._balance -= amount
        return True

    def display(self) -> None:
        print(f"{self.owner} balance: ${self._balance:.2f}")

def main():
    account = BankAccount("Taylor", 500)
    account.deposit(125)
    account.withdraw(80)
    account.display()

if __name__ == "__main__":
    main()
