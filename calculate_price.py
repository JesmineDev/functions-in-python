# Discount calculation function
def calculate_price(price, discount):
    discounted_price = price - (price * discount / 100)
    return discounted_price


# Obtaining values ​​for discount calculation
user_price = int(input("Enter product price:"))
user_discount = int(input("Enter discount percentage:"))

final_price = calculate_price(user_price, user_discount)
print(f"Final price : {final_price}")