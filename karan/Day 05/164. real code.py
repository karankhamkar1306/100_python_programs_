age = 25
has_ticket = True

can_enter = age >= 18 and has_ticket
print(can_enter)

gets_discount = age < 12 or age >= 65
print(gets_discount)

print(not has_ticket)
