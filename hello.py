# My Basic Hello World Script
# Author: Abiloye Iyanuoluwa John

import datetime

# Get the current date and time
now = datetime.datetime.now()

print()  # Blank line for spacing

# Ask for the user's name
name = input("What's your name? ")

# Greet the user
print(f"Hello, {name}! Nice to meet you.")
print()

# Display current date and time
print(f"Current date and time: {now.strftime('%Y-%m-%d %H:%M:%S')}")
print()  # Added parentheses to actually print a blank line

# End message
print("This is my Hello World program in Python.")
print()
