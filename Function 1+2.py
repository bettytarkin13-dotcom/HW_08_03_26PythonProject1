import random
import time

def get_lucky_numbers(amount: int) -> tuple[int]:
    numbers = []
    for i in range(amount):
        num = random.randint(1, 100)
        numbers.append(num)
    return tuple(numbers)

def input_until_lucky(lucky_numbers: tuple, max_attempts: int = 10) -> int:
    attempts =0

    while attempts < max_attempts:
        try:
            num=int(input("Enter a number: "))
            attempts += 1
        except ValueError:
            print("invalid input, please try again")
            continue
        if num in lucky_numbers:
            print("congratulations! You guessed the lucky number.")
            return attempts
        else:
            print(f"Not a lucky number, try again! ({attempts}/{max_attempts} attempts)")

    print("You lost! No more attempts left.")
    return attempts

lucky_numbers=get_lucky_numbers(3)
print("Lucky numbers have been generated! Try to guess them")

attempts=input_until_lucky(lucky_numbers,max_attempts=10)

print("number of attempts:",attempts)

time.sleep(5)
print("The lucky numbers are:",lucky_numbers)
