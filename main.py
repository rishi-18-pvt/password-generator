import random
import string


def generate_password(min_Length,numbers=True,Special_Characters=True):
    letters = string.ascii_letters
    Digits = string.digits
    special = string.punctuation

    characters = letters
    if numbers:
        characters += Digits
    if Special_Characters:
        characters += special

    pwd = ""
    meets_criteria = False
    has_number = False
    has_special = False

    while not meets_criteria or len(pwd) < min_Length:
        new_char = random.choice(characters)
        pwd += new_char

        if new_char in Digits:
            has_number = True
        elif new_char in special:
            has_special = True

        meets_criteria = True
        if numbers:
            meets_criteria = has_number
        if Special_Characters:
            meets_criteria = meets_criteria and has_special

    return pwd


    
min_length = int(input("Enter the minimum length: "))
has_number = input("Do you want to have numbers (y/n)").lower() =="y"
has_special = input("Do you want to have special Characters (y/n)")== "y"
pwd = generate_password(min_length,has_number,has_special)
print("Your password is: ",pwd)


