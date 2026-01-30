"""
TASK 4: Loops & Iterations
File: loop_tasks.py
Author: Rohith Arige

This script demonstrates:
- for loop
- while loop
- break and continue
- string iteration
- multiplication table
- range with steps
- real-world examples
"""

# 1. Print numbers from 1 to 100 using for loop
print("\n1. Numbers from 1 to 100:")
for i in range(1, 101):
    print(i, end=" ")
print("\n")

# 2. Countdown timer using while loop
print("2. Countdown Timer:")
count = 10
while count > 0:
    print(count)
    count -= 1
print("Countdown Finished!\n")

# 3. Demonstration of break and continue
print("3. Break and Continue Example:")
for i in range(1, 11):
    if i == 5:
        print("Skipping 5 using continue")
        continue
    if i == 9:
        print("Stopping loop at 9 using break")
        break
    print(i)
print()

# 4. Iterate over string characters
print("4. Iterating Over String Characters:")
name = "Python"
for char in name:
    print(char)
print()

# 5. Generate multiplication table
print("5. Multiplication Table of 7:")
num = 7
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
print()

# 6. Using range with steps
print("6. Even numbers from 2 to 50:")
for i in range(2, 51, 2):
    print(i, end=" ")
print("\n")

# 7. Loop with condition (Odd & Even)
print("7. Odd and Even Classification:")
for i in range(1, 21):
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")
print()

# 8. Real-world Example: ATM PIN Verification
print("8. ATM PIN Verification Example:")
correct_pin = "1234"
attempts = 3

while attempts > 0:
    pin = input("Enter your PIN: ")
    if pin == correct_pin:
        print("Access Granted ✅")
        break
    else:
        attempts -= 1
        print(f"Wrong PIN ❌ Attempts left: {attempts}")
else:
    print("Card Blocked 🚫")

print("\n--- Program Completed Successfully ---")
