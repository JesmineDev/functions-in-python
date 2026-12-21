# A function to determine whether a number is even or odd
def check_number(number):
    if number % 2 == 0:
        return "even"
    else:
        return "odd"

try:
    # Getting a number from the user
    user_number = int(input("Enter the number:"))

    even_or_odd = check_number(user_number)
    print(f"The number is {even_or_odd}.")
except ValueError:
    print("Invalid number")