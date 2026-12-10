# Program demonstrating loops in Python

# PIN verification using a while loop
pin = 1234
attempts = 0

while attempts < 3:
    input_pin = int(input("Enter pin number: "))

    if input_pin == pin:
        print("Success")
        break

    attempts += 1
    if attempts < 3:
        print("Incorrect pin")
else:
    print("Pin is blocked")


# Calculate the sum of digits in a string using a for loop
s = "123456789"
digit_sum = 0

for char in s:
    digit_sum += int(char)

print(f"Sum of the s values: {digit_sum}")


# While loop with an else clause
i = 0
while i < 3:
    print(f"i is {i}")
    i += 1
else:
    print("Loop ended normally")