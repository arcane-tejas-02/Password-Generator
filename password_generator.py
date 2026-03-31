import random
import string

print("Password generator ")

length =int(input("Enter the Length of the Password: "))

use_numbers=input("Include Numbers? (y/n): ").lower()
use_symbols=input("Include Symbols? (y/n): ").lower()


characters=string.ascii_letters

if use_numbers=='y':
    characters+=string.digits

if use_symbols=='y':
    characters+=string.punctuation

password=""

for i in range(length):
    password+=random.choice(characters)

print(f"\nGenerated Password is : {password}")