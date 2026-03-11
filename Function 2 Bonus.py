def input_until_lucky(lucky_numbers: tuple) -> int:
    attempts = 0

    while True:
        try:
            num = int(input("enter a number: "))
            attempts += 1
        except ValueError:
            print("invalid, please enter a number")
            continue

        if num in lucky_numbers:
            break

    return attempts


lucky_numbers = (13, 99, 18)
result = input_until_lucky(lucky_numbers)
print(result)