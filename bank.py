
# Creates the BankAccount class with methods
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, money):
        while money < 0:
            money = int(input("Invalid, please enter a new number: "))
        self.balance += money
        print("Amount deposited:", money, "\nNew Balance:", self.balance)

    def Withdrawal(self, Withdrawal_amount):
        while Withdrawal_amount < 0:
            Withdrawal_amount = int(input("Invalid, please enter a new number: "))
        if self.balance >= Withdrawal_amount: 
            self.balance -= Withdrawal_amount
            print("Withdrew:", Withdrawal_amount, "\nBalance remaining:", self.balance)
        else:
            print("Sorry, you do not have that much money to Withdrawal")

# Initializes user1
user1 = BankAccount("John", 0)
user2 = BankAccount("Maria", 100)

# Creates menu for user to choose what to do and calls the proper methods
name = input("What is your username? ")
accounts = {"John": user1, "Maria": user2}
account = accounts[name]

response = input("Welcome! \nWould you like to Withdrawal, Deposit, Check Balance or Exit? ")
while response != "Exit":
    if response == "Withdrawal":
        account.Withdrawal(int(input("Please select the amount you would like to Withdrawal: ")))
    elif response == "Deposit":
        account.deposit(int(input("Please enter the amount you would like to deposit: ")))
    elif response == "Check Balance":
        print(account.balance)
    response = input("Is there anything else you would like to? ")
print("Thank you for banking with us!")
