# https://leetcode.com/problems/number-of-good-pairs/description/



import random
import time

OPERATORS = ["+", "-", "*"]
MIN_OPERAND = 3
MAX_OPERAND = 12
TOTAL_PROBLEMS = 1
NUMBER_OF_STUDENTS = 3
list_times = []
participations_and_time = {}


def generate_problem():
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    operator = random.choice(OPERATORS)

    expr = str(left) + " " + operator +" " + str(right)
    answer = eval(expr)
    return expr, answer


for participant in range(1, NUMBER_OF_STUDENTS+1):
    wrong = 0
    input("Press enter to start student #" + str(participant))
    print("--------------------")
    start_time = time.time()
    for i in range(TOTAL_PROBLEMS):
        expr, answer = generate_problem()
        while True:
            guess = input("Problem #" + str(i + 1) + ": " + expr + " = ")
            if guess == str(answer):
                break
            wrong += 1
    end_time = time.time()
    total_time = round(end_time - start_time, 2)
    list_times.append(total_time)
    print("--------------------")
    print("Nice work! You finished in", total_time, "time")

for i, t in enumerate(list_times):
    participations_and_time[i] = t
    fastest_participant = min(participations_and_time, key=participations_and_time.get)
    time_of_fastest_participant = participations_and_time[fastest_participant]
print("The fastest student is ", fastest_participant + 1, "and his time is", time_of_fastest_participant)


