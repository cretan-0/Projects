import random
winnerNumber = random.randint(0,10) # numbers are: [0, 1, 2, 4, 5, 6, 7, 8, 9, 10]   ---> randint (numbers from lower band to upper one)
# print(random.randrange(-1, 11)) # numbers are: [-1, 0, 1, 2, 4, 5, 6, 7, 8, 9, 10] ---> the last element is not part of the list, it's just the upper limit 
# number from lower band to upper - 1
numberOfLifes = 5
while numberOfLifes:
    choice = int(input("Choose a number between 0 and 10: "))
    if choice == winnerNumber:
        print(f"Congrats! You're win! The winner number is {winnerNumber}")
        break
    else:
        print(f"Try another one, you have {numberOfLifes} chances left!")
    numberOfLifes -= 1