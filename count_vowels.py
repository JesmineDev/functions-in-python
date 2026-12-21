# A function to count vowels in a text
def count_vowels_function(text):
    a= e= i= o= u = 0
    for j  in text:
        if j == "a":
            a += 1
        elif j == "e":
            e += 1
        elif j == "i":
            i += 1
        elif j == "o":
            o += 1
        else:
            u += 1
    return a, e, i, o, u


# Getting text from the user
user_text = input("Enter your note:").lower()

a, e, i, o, u = count_vowels_function(user_text)
print(f"Aa = {a}")
print(f"Ee = {e}")
print(f"Ii = {i}")
print(f"Oo = {o}")
print(f"Uu = {u}")