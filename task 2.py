age = 19
height = 5.4
name = "Student"
is_active = True

print("Age:", age, "Type:", type(age))
print("Height:", height, "Type:", type(height))
print("Name:", name, "Type:", type(name))
print("Active Status:", is_active, "Type:", type(is_active))

print("-----------------------------")

# Arithmetic operations
x = 15
y = 4

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Remainder:", x % y)

print("-----------------------------")

# Type conversion
num_text = "30"
num_int = int(num_text)
num_float = float(num_text)

print("String:", num_text, type(num_text))
print("Integer:", num_int, type(num_int))
print("Float:", num_float, type(num_float))

print("-----------------------------")

# Error handling during conversion
wrong_value = "hello"

try:
    result = int(wrong_value)
    print(result)
except ValueError:
    print("Conversion failed because input is not a number")

print("-----------------------------")

# String and number concatenation
marks = 88
print("Marks obtained = " + str(marks))

print("-----------------------------")

# Dynamic typing demonstration
value = 50
print("Value:", value, "Type:", type(value))

value = "Python Programming"
print("Value:", value, "Type:", type(value))

value = 6.25
print("Value:", value, "Type:", type(value))
