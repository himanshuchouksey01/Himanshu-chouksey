""" create a game for guessing number"""


# n = int(input("enter any number btw 0 to 9 : "))
        
# secret_number = 5
# if n == 5 :
#     print("you won the match!")
# else:
#     print("wrong guessing!")


""" Create game """

import random
secret = random.randint(1,100)

attempts = 0
guess = None 

while guess != secret:
    guess = int(input("Guess the number btw 1 and 100 : "))
    attempts += 1

#     if guess < secret:
#         print("too low")
#     elif guess > secret:
#         print("too high")

# print("Correct! you guessed")


""" Head  or tail """
import random
score = 0
guess = input("Enter head or tail (h/t) ")

while guess == random.choice(['h','t']):
    score += 1
    print('Correct ',score)
    guess = input('Head or tails ? (h/t)')
print('Wrong! game over' , "final score", score)