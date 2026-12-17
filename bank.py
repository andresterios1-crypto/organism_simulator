class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, money):
        self.balance += money
        print("Amount deposited:", money, "\nNew Balance:", self.balance)

    def withdrawl(self, withdrawl_amount):
        if self.balance >= withdrawl_amount: 
            self.balance -= withdrawl_amount
            print("Withdrew:", withdrawl_amount, "\nBalance remaining:", self.balance)
        else:
            print("Sorry, you do not have that much money to withdrawl: ")

user1 = BankAccount("John", 0)

response = input("Welcome! \nWould you like to Withdrawl, Deposit, Check Balance or Exit? ")
while response != "Exit":
    if response == "Withdrawl":
        user1.withdrawl(int(input("Please select the amount you would like to withdrawl: ")))
    elif response == "Deposit":
        user1.deposit(int(input("Please enter the amount you would like to deposit: ")))
    elif response == "Check Balance":
        print(user1.balance)
    response = input("Is there anything else you would like to? ")
print("Thank you for banking with us!")
