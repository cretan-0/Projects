print("Welcome to my computer quiz!")
score = 0
playing = input("Do you want to play (y/n? ").lower()
if playing != 'y':
    quit()
print("Okay! :) Let's play!")

answer = input("1. What does CPU stand for? ").lower()
print("Correct!") if answer == "central processing unit" else print("Incorrect!")
score += 1 if answer == "central processing unit".lower() else 0

answer = input("2. What does GPU stand for? ").lower()
print("Correct!") if answer == "graphics processing unit" else print("Incorrect!")
score += 1 if answer == "graphics processing unit".lower() else 0

answer = input("3. What does RAM stand for? ").lower()
print("Correct!") if answer == "Random access memory".lower() else print("Incorrect!")
score += 1 if answer == "Random access memory".lower()  else 0

print(f"You're score is {score} of 3")
print(f"You got {((score/3)*100)} ")