print("POWER OF TWO SCANNER")

n = 16

print("\nPART 1: n & (n-1)")
print("n =", n, "->", bin(n))
print("n - 1 =", n - 1, "->", bin(n - 1))
print("Result =", n & (n - 1))

def is_power_of_2(num):
    return num > 0 and (num & (num - 1)) == 0

numbers = [1, 2, 4, 6, 8, 12, 16, 18, 32]

print("\nPART 2: Power of 2")
for num in numbers:
    print(num, "->", is_power_of_2(num))

def is_power_of_4(num):
    return is_power_of_2(num) and (num.bit_length() - 1) % 2 == 0

print("\nPART 3: Power of 4")
for num in numbers:
    print(num, "->", is_power_of_4(num))

def is_power_of_8(num):
    return is_power_of_2(num) and (num.bit_length() - 1) % 3 == 0

print("\nPART 4: Power of 8")
for num in numbers:
    print(num, "->", is_power_of_8(num))

def binary_power(base, exponent):
    answer = 1

    while exponent > 0:
        if exponent & 1:
            answer *= base
        base *= base
        exponent >>= 1

    return answer

print("\nPART 5: Binary Exponentiation")
print("2^5 =", binary_power(2, 5))
print("3^4 =", binary_power(3, 4))
print("5^3 =", binary_power(5, 3))

print("\nPOWER SCANNER COMPLETE")