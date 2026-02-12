import random
import string
length = int(input("HOW MUCH LENGTH DO YOU NEED:"))
a = input("DO YOU WANT NUMBERS YES/NO:")
b = input("DO YOU WANT SYMBOLS YES/NO:")

letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

characters = letters


if a == "yes" or a == "YES":
    characters += numbers
if b == "yes" or b == "YES":
    characters += symbols

password = ""
for i in range(length):
    password += random.choice(characters)
print("YOUR PASSWORD IS:", password)