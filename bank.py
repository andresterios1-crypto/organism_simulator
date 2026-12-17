class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, money):
        self.balance += money

    def withdrawl(self, withdrawl_amount):
        if self.balance >= withdrawl_amount: 
            self.balance -= withdrawl_amount
            print("Withdrew:", withdrawl_amount, "\nBalance remaining:", self.balance)
        else:
            print("Sorry, you do not have that much money to withdrawl: ")

user1 = BankAccount("John", 0)

user1.deposit(int(input("Please enter the amount you would like to deposit: ")))
user1.withdrawl(int(input("Please select the amount you would like to withdrawl: ")))
print (user1.name, user1.balance)