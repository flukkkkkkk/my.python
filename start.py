print("Hello Python")

name = input("Enter your name: ")

print("Hello", name)
name = "Krit"
age = 20
height = 170.5
student = True

print(name)
print(age)
print(type(height))
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)
score = 80

if score >= 80:
    print("Grade A")

elif score >= 70:
    print("Grade B")

else:
    print("Grade C")
  
for i in range(5):
    print("Hello", i)
fruits = ["Apple", "Banana", "Orange"]

print(fruits[0])

numbers = [5, 2, 8, 1]

numbers.append(10)
numbers.sort()

print(numbers)


print("===== PYTHON CALCULATOR =====")

num1 = float(input("Enter first number: "))
operator = input("Enter operator (+ - * /): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    print("Result:", num1 + num2)

elif operator == "-":
    print("Result:", num1 - num2)

elif operator == "*":
    print("Result:", num1 * num2)

elif operator == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid operator")
