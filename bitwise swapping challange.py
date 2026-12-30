x = 12
y = 8
print("\nPart 1: XOR Swap")
x ^= y
y ^= x
x ^= y
print("x =", x, "y =", y)

number = 3
print("\nPart 2 : Left Shift")
for i in range(1, 5):
    print(number, "<<", i, "=", number << i)

num1 = -10
num2 = 5
print("\nPart 3: Sign Detection")
if (num1 < 0) ^ (num2 < 0):
    print("Different signs")
else:
    print("Same signs")

dividend = 20
divisor = 4
quotient = 0
remainder = dividend
while remainder >= divisor:
    remainder -= divisor
    quotient += 1
print("\nPart 4: Division")
print("Quotient:", quotient)
print("Remainder:", remainder)