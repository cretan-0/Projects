import random

top_of_range = input("Type a number: ")
if top_of_range.isdigit(): # verificam daca inputul este numar
    top_of_range = int(top_of_range) # se face conversia acestuia la int, deoarece functia input() returneaza un str ca "25" si noi facem int("25") care va returna 25
    if top_of_range <= 0: # verificam ca numarul sa nu fie mai mic decat limita inferioara
        print("Please type a number larget than 0 next time!")
        quit()
else:
    print("Please type a number next time!") # daca inputul nu este numar, va aparea acest mesaj
    quit() # si se va iesi din aplicatie

random_number = random.randint(0, top_of_range) # se va genera un numar oarecare din intervalul [0, top_of_range]
guesses = 0 # variabila unde vom stoma numarul total de incercari
while True:
    guesses += 1
    user_guess = input("Make a guess: ")
    if user_guess.isdigit(): # verificam daca inputul nostru este un numar
        user_guess = int(user_guess) # apoi il convertim la int
    else:
        print("Please type a number next time!")
        continue # in caz ca nu am scris un numar, aceasta comanda ne va directiona direct la prima linie dupa while loop
    if(user_guess == random_number):
        print("You got it!")
        break
    elif user_guess > random_number:
        print("you're above the number!")
    else:
        print("You're below the number!")
print("You got it in", guesses, "guesses")