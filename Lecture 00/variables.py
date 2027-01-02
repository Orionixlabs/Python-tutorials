# Remember to comment on your code from now on.
name = input("What's your name? ").strip().title()

# Removing whitespace from input
# name = name.strip()

# capitalize
# name = name.capitalize()  btw this only capitalises the 1st letter of a sentence.
# name = name.title() --But you can add this to line 11 to lessen lines of code.

first = name.split()[1] #thi increase in no in box the change brought in output name.

# print("Hello,",name) -- this is one way of doing it
# The f stands for formatter.This is my preferred way of doing things.
print(f"Hello, {first}")

# This is known as escaping
# print("Hello \"Linus\"")
