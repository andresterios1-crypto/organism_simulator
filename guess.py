import random

random_int = random.randint(1,10)
print("For testing this is ths random number:", random_int)

print("This is a fun little python game. All you have to do is guess a number between 1 and 10")

# Final version I wrote

def get_valid_response(message):
    guess = int(input(message))
    while not(1 <= guess <= 10):
        guess = int(input("Please input a number between 1 and 10: "))
    return guess

guess  = get_valid_response("Please make your first guess: ")
while guess != random_int:
    if guess > random_int:
        print("Your guess was too high!")
        guess = get_valid_response("Please guess again: ")
    else:
        print("Your guess was too low!")
        guess = get_valid_response("Please guess again: ")
print("Thats correct!! You win!")
    



# written using while loops
# while not (1 <= guess <= 10):
#     guess = int(input("Please intput and integer between 1 and 10: "))
# while guess != random_int:
#     guess = int(input("Please check again: "))
#     while not (1 <= guess <= 10):
#         guess = int(input("Please intput and integer between 1 and 10: "))
# print("Thats the correct answer!!!")

#written by claude
# import random

# def get_valid_guess(message):
#     guess = int(input(message))
#     while not (1 <= guess <= 10):
#         guess = int(input("Please input an integer between 1 and 10: "))
#     return guess

# random_int = random.randint(1, 10)

# guess = get_valid_guess("Guess a random number between 1 and 10: ")
# while guess != random_int:
#     guess = get_valid_guess("Please try again: ")
# print("That's the correct answer!!!")
    

    
    



