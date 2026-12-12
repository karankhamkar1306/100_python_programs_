p1 = 7 > 3 and 2 > 5
p2 = not (4 == 4.0)
p3 = "apple" < "Apple"
p4 = 10 > 5 > 2
p5 = bool("False")
p6 = (True or False) and not False

print(p1)
print(p2)
print(p3)
print(p4)
print(p5)
print(p6)
import sys

sys.path.insert(0, "../src")
from course_tools import check, check_output
