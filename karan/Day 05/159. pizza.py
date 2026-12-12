name = input("What is your name? ")
pizzas = int(input("How many pizzas do you have? "))
people = int(input("How many people are sharing? "))

slices = pizzas * 8
each = slices // people

print("Hello", name)
print("Total slices:", slices)
print("Slices each:", each)


import sys

sys.path.insert(0, "../src")
from course_tools import check, check_output
