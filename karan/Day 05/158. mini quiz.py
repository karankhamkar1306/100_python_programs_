# your code here
answer = int(input("What is 7 * 8? "))

correct_answer = 7 * 8
difference = abs(answer - correct_answer)

print("Your answer:", answer)
print("Correct answer:", correct_answer)
print("Difference:", difference)
import sys

sys.path.insert(0, "../src")
from course_tools import check, check_output
