A = int(input("Hur långt kastade Alice? "))
B = int(input("Hur långt kastade Bertil? "))
if A > B and A <= 21 or B > 21 and A <= 21:
    print("Alice vann")
elif B > A and B <= 21 or A > 21 and B <= 21:
    print("Bertil vann")
else:
    print("Jack vann")