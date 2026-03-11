#Function 1
import random

def get_lucky_numbers(amount:int)->tuple[int]:
    numbers = []

    for i in range(amount):
        num=random.randint(1,100)
        numbers.append(num)
    return tuple(numbers)
print(get_lucky_numbers(3))
