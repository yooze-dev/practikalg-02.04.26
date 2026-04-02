import random
import math

# 1 zadanie

# print("Calculator")
# try:
#     num1 = float(input("Enter the first number: "))
#     num2 = float(input("Enter the second number: "))
#     op = input("Enter the opernum1tion (+, -, *, /): ")

#     if op == "+":
#         result = num1 + num2
#     elif op == "-":
#         result = num1 - num2
#     elif op == "*":
#         result = num1 * num2
#     elif op == "/":
#         if num2 == 0:
#             print("Error: You can't divide by 0.")
#             result = None
#         else:
#             result = num1 / num2
#     else:
#         print("Invalid operation")
#         result = None

#     if result != None:
#         print(f"Result: {round(result, 2)}")
# except ValueError:
#     print("Error: Please enter valid numbers.")


# 2 zadanie

# while True:
#     print("Guess a number from 1 to 100")
#     guessnumber = random.randint(1, 100)
#     attemps = 0

#     while True:
#         try:
#             number = int(input("Enter your number"))
#             attemps += 1
#             if number < guessnumber:
#                 print("Higher")
#             elif number > guessnumber:
#                 print("Lower")
#             else:
#                 print(f"Good! You guessed the number, it's a {guessnumber}, attemps = {attemps}")
#                 break
#         except ValueError:
#             print("Error: Please enter an integer.")

# 3 zadanie

# print("Multiplication table")

# for i in range(1, 11):
#     for k in range(1, 11):
#         print(f"{i*k:>4}", end=" ")
#     print()


# 4 zadanie

# print("Square fences")
# try:
#     a = float(input("Enter the value a"))
#     b = float(input("Enter the value b"))
#     c = float(input("Enter the value c"))

#     if a == 0:
#         if b == 0:
#             print("No roots")
#         else:
#             print(f"x = {-c/b:.2f}")
#     else:
#         d = b*b - 4*a*c
#         if d < 0:
#             print("No roots")
#         elif d == 0:
#             print(f"x = {-b/(2*a):.2f}")
#         else:
#             x1 = (-b - math.sqrt(d)) / (2*a)
#             x2 = (-b + math.sqrt(d)) / (2*a)
#             print(f"x1 = {x1:.2f}, x2 = {x2:.2f}")
# except ValueError:
#     print("Error: Please enter valid numbers.")                               

# 5 zadanie

# 1 method str

# print("Sum of digits")
# try:
#     num_str = input("Enter a positive integer: ")
#     num = int(num_str)
#     if num < 0:
#         print("Error: Enter a positive integer")
#     else:
#         total = 0
#         for digit in num_str:
#             total += int(digit)
#         print(f"Sum of digits: {total}")
# except ValueError:
#     print("Error: Enter an integer")

# 2 method division 10

# print("Sum of digits")
# try:
#     num = int(input("Enter a positive integer: "))
#     if num < 0:
#         print("Error: Enter a positive integer")
#     else:
#         total = 0
#         temp = num
#         while temp > 0:
#             total += temp % 10
#             temp //= 10
#         print(f"Sum of digits: {total}")
# except ValueError:
#     print("Error: Enter an integer")


# 6 zadanie

# print("Prime number check")
# try:
#     num = int(input("Enter a number: "))
#     if num < 2:
#         print("Not prime (less than 2)")
#     else:
#         is_prime = True
#         first_divisor = None
#         for i in range(2, int(math.sqrt(num)) + 1):
#             if num % i == 0:
#                 is_prime = False
#                 first_divisor = i
#                 break
#         if is_prime:
#             print("Prime number")
#         else:
#             print(f"Composite number. First divisor: {first_divisor}")
# except ValueError:
#     print("Error: Enter an integer")


# 7 zadanie

# numbers = []
# for takprosto in range(20):
#     numbers.append(random.randint(10, 99))

# print("Generated numbers:")
# for num in numbers:
#     print(num, end=" ")
# print()

# max_num = numbers[0]
# for num in numbers:
#     if num > max_num:
#         max_num = num

# min_num = numbers[0]
# for num in numbers:
#     if num < min_num:
#         min_num = num

# total = 0
# for num in numbers:
#     total += num
# avg = total / len(numbers)

# even_count = 0
# for num in numbers:
#     if num % 2 == 0:
#         even_count += 1

# ends_with_5 = 0
# for num in numbers:
#     if num % 10 == 5:
#         ends_with_5 += 1

# print(f"Maximum: {max_num}")
# print(f"Minimum: {min_num}")
# print(f"Average: {avg:.2f}")
# print(f"Even numbers count: {even_count}")
# print(f"Numbers ending with 5: {ends_with_5}")

# 8 zadanie

# print("Caesar cipher")
# text = input("Enter text (Latin letters and spaces): ")
# try:
#     shift = int(input("Enter shift (1-25): "))
#     if shift < 1 or shift > 25: raise ValueError

#     result = []
#     for ch in text:
#         if ch.isalpha():
#             if ch.isupper():
#                 result.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
#             else:
#                 result.append(chr((ord(ch) - ord('a') + shift) % 26 + ord('a')))
#         else:
#             result.append(ch)

#     print(f"Encrypted: {''.join(result)}")
# except ValueError:
#     print("Error: Shift must be 1-25")

# 9 zadanie

# shopping_list = []

# while True:
#     print("Shopping List")
#     print("1. Add item")
#     print("2. Remove item")
#     print("3. Show list")
#     print("4. Exit")
#     choice = input("Choose option: ")

#     if choice == "1":
#         item = input("Enter item name: ").strip()
#         if item:
#             shopping_list.append(item)
#             print(f"Added: {item}")
#         else:
#             print("Error: Name cannot be empty")

#     elif choice == "2":
#         item = input("Enter item name to remove: ").strip()
#         if item in shopping_list:
#             shopping_list.remove(item)
#             print(f"Removed: {item}")
#         else:
#             print(f"Error: {item} not found")

#     elif choice == "3":
#         if shopping_list:
#             print("Your shopping list:")
#             for i in range(len(shopping_list)):
#                 print(f"{i+1}. {shopping_list[i]}")
#         else:
#             print("List is empty")

#     elif choice == "4":
#         print("Goodbye!")
#         break

#     else:
#         print("Error: Invalid choice")


# 10 zadanie 

# print("Area calculator")
# shape = input("Enter shape (circle, square, rectangle, triangle): ").lower()

# try:
#     if shape == "circle":
#         r = float(input("Enter radius: "))
#         if r < 0:
#             raise ValueError
#         area = math.pi * r ** 2
#         print(f"Circle area: {area:.2f}")

#     elif shape == "square":
#         a = float(input("Enter side: "))
#         if a < 0:
#             raise ValueError
#         area = a ** 2
#         print(f"Square area: {area:.2f}")

#     elif shape == "rectangle":
#         a = float(input("Enter length: "))
#         b = float(input("Enter width: "))
#         if a < 0 or b < 0:
#             raise ValueError
#         area = a * b
#         print(f"Rectangle area: {area:.2f}")

#     elif shape == "triangle":
#         base = float(input("Enter base: "))
#         h = float(input("Enter height: "))
#         if base < 0 or h < 0:
#             raise ValueError
#         area = 0.5 * base * h
#         print(f"Triangle area: {area:.2f}")

#     else:
#         print("Error: Unknown shape")

# except ValueError:
#     print("Error: Enter positive numbers")