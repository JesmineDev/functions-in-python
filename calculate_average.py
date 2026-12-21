# GPA calculation function
def calculate_average(score1, score2, score3):
    average = (score1 + score2 + score3) / 3
    return average

try:
    user_score1 = float(input("Enter first score:"))
    user_score2 = float(input("Enter second score:"))
    user_score3 = float(input("Enter third score:"))

    final_score = calculate_average(user_score1, user_score2, user_score3)

    if final_score >= 10:
        print(f"Your final score {final_score}")
        print("You have passed.")
    else:
        print(f"Your final score {final_score}")
        print("You have failed.")

except ValueError:
    print("Please enter valid scores!")