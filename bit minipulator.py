
switch_value = 45

def show_bits(number):
    return bin(number)[2:]


print("Switch Value:", switch_value)
print("Binary Form:", show_bits(switch_value))

binary_value = show_bits(switch_value)
set_bits = binary_value.count("1")
zero_bits = binary_value.count("0")

print("\nPART 1: Set Bits and Zero Bits")
print("ON Switches:", set_bits)
print("OFF Switches:", zero_bits)

count = 0
temp = switch_value

while temp > 0:
    count += temp & 1
    temp >>= 1

print("\nPART 2: Counting Set Bits")
print("Number of ON switches:", count)

position = 1
temp = switch_value

while temp > 0 and not (temp & 1):
    position += 1
    temp >>= 1

print("\nPART 3: First Set Bit")
print("First ON switch position:", position)

print("\nPART 4: Building a Bit Mask")

for i in range(6):
    mask = 1 << i
    print("Bit", i, "Mask:", mask, "Binary:", show_bits(mask))

switch_names = [
    "Living Room Light",
    "Fan",
    "Air Conditioner",
    "Door Lock",
    "Garden Light",
    "Security Camera"
]
print("\nPART 5: Check if the Nth Bit is Set")

for i in range(6):
    if switch_value & (1 << i):
        print(switch_names[i], "is ON")
    else:
        print(switch_names[i], "is OFF")

print("Switch Value:", switch_value)
print("Binary Form:", show_bits(switch_value))
print("Total ON Switches:", count)
print("First ON Switch Position:", position)
