class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.__balance = balance
        self.transactions = []
    
    def __str__(self):
        return f"Account owner: {self.owner}\nAccount balance: ${self.__balance}"
    
    def deposit(self,amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transactions.append(f"+ ${amount}")
        print(f"Deposited ${amount}")

    def withdraw(self,amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient __balance")
        else:
            self.__balance -= amount
            self.transactions.append(f"- ${amount}")
            print(f"Withdrew ${amount}")
    
    def get_balance(self):
        return self.__balance
    
    def show_history(self):
        if not self.transactions:
            print("No transactions yet.")
        else:
            print("\n---Transaction history---")
            for transaction in self.transactions:
                print(transaction)

class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=0.05):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Interest added at {self.interest_rate*100}%")

def main():
    print("=== CLI Bank Simulator ===")
    name = input("Enter your name: ")
    acc_type = input("Account type? (basic/savings): ").strip().lower()

    if acc_type == "savings":
        account = SavingsAccount(name, balance=1000)
    else:
        account = BankAccount(name, balance=1000)

    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Balance\n4. History")
        if acc_type == "savings":
            print("5. Add Interest")
        print("6. Exit")

        choice = input("> ").strip()

        if choice == "1":
            amount = int(input("Amount to deposit: ₹"))
            account.deposit(amount)
        elif choice == "2":
            amount = int(input("Amount to withdraw: ₹"))
            account.withdraw(amount)
        elif choice == "3":
            print(account)                   
        elif choice == "4":
            account.show_history()
        elif choice == "5" and acc_type == "savings":
            account.add_interest()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

main()