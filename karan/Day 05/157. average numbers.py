# your code here
num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))
num3 = float(input("enter third number: "))
average = (num1 + num2 + num3) / 3
print(f"average: {average:.2f}")
import sys

sys.path.insert(0, "../src")
from course_tools import check, check_output
