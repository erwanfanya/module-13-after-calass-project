
secret_num = int(input("enter a number: "))
access_key = int(input("enter a number: "))

print("binary form", bin(secret_num)[2:])
print("binary form", bin(access_key)[2:])

input("AND both bits must be 1 Press Enter ")
print(str(secret_num) + " =", bin(secret_num)[2:])
print(str(access_key) + " =", bin(access_key)[2:])
print(str(secret_num) + " and " + str(access_key) + " = ", bin(secret_num & access_key)[2:])

input("OR one bit must be 1 Press Enter ")
print(str(secret_num) + " | " + str(access_key) + " = ", bin(secret_num | access_key)[2:])

input("NOT flips every bit Press Enter ")
print(str(secret_num) + " flipped =", bin(~secret_num)[2:])

input("XOR different bits give 1 Press Enter ")
print(str(secret_num) + " ^ " + str(access_key) + " = ", bin(secret_num ^ access_key)[2:])

input("Left shift multiplies by 2 Press Enter ")
print(f"{access_key} << 1 =", bin(access_key << 1)[2:])

input("Right shift divides by 2 Press Enter ")
print(f"{secret_num} >> 1 =", bin(secret_num >> 1)[2:])

input("BIT SCANNER Press Enter ")
position = int(input("Enter bit position to scan: "))
mask = 1 << position

if secret_num & mask:
    print("Bit is ON")
else:
    print("Bit is OFF")

input("FLIP SELECTED BIT Press Enter ")
print("Original:", bin(secret_num)[2:])
print("Flipped:", bin(secret_num ^ mask)[2:])

input("COUNT ON BITS Press Enter ")
print("Secret number ON bits:", bin(secret_num).count("1"))
print("Access key ON bits:", bin(access_key).count("1"))

input("ACCESS CHECK Press Enter ")

if secret_num == access_key:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")
