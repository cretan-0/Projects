name = input("Type your name: ")
print("Welcome,",name,"to this adventure")
answer = input("You're on a dirt road, it has come to an end and you can go left or right. Which way would you like to go?").lower()
if answer == 'left':
    answer = input("You come to a river. You can walk arount it or you swim accross? Type walk to walk around and swim to swim accross (walk/swim)").lower()
    if answer == "swim":
        print("You swam accross and were eaten by an alligator")
    elif answer == "walk":
        print("You walked for many miles, ran out of water and lost the game!")
    else:
        print("Not a valid option! You lose.")
elif answer == 'right':
    answer = input("You come to a bridge, it looks wobbly, do to want to cross it or head back (cross/back)?").lower()
    if answer == "back":
        print("You go back and lose!")
    elif answer == "cross":
        answer = input("You cross the bridge and meet a stranger. Do you talk to him (yes/no)?").lower()
        if answer == "yes":
            print("You talk to the stranger and they give you gold! You win! Congrats,",name,'!')
        elif answer == "no":
            print("You ignore the stranger and they are offended and you lose!")
        else:
            print("Not a valid option! You lose.")
    else:
        print("Not a valid option! You lose.")
else:
    print("Not a valid option! You lose.")
print("Thanks for trying",name,"!")