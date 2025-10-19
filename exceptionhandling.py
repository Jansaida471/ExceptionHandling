# 1.Syntax Error Check
# Write a small code snippet that will produce a compile-time (syntax) error. Then fix it.
# Example: Missing colon in an if statement.
# a=10
# if a>50
#     print(a)

# 2.ZeroDivisionError
# Take two numbers from the user and perform division. Handle the case when the denominator is 0.
try :
    a=10
    b=0
    c=a/b
    print(c)
except ZeroDivisionError as e:
    print("Error",e)


# 3.ValueError
# Ask the user for their age. Handle the case when the user enters a string instead of a number.
try:
    age=int(input("Enter your age:"))
    if age >=18:
        print("Adult")
except ValueError as e:
    print("value error you enter string",e)


# 4.TypeError
# Try adding an integer and a string together. Handle the error.
try:
    a=10
    b="saida"
    c=a+b
    print(c)
except TypeError as e:
    print ("type error int and string not addable",e)

# 5.Finally Block
# Write a program that takes an integer input. No matter what error occurs, print "Program Completed" using finally
try:
    a=int(input("Enter a number"))
    a1=input("Enter name")
    b=a1+a
except TypeError as e:
    print(e)
finally:
    print ("Program Completed")


# 6.Multiple Exceptions
# Ask the user for two numbers and perform division. Handle both ZeroDivisionError and ValueError separately.
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
except ValueError:
    print("Error: Invalid input! Please enter numbers only.")
finally:
    print("Program Completed")


# 7.File Handling Error
# Try to open a file named student_data.txt. If it doesn’t exist, show a proper error message.
try:
    f = open("student_data.txt", "r")
    content = f.read()
    print(content)
    f.close()
except FileNotFoundError:
    print("Error: The file 'student_data.txt' does not exist.")
finally:
    print("Program Completed")

# 8.Catch All Exceptions
# Write a program that asks for a number and prints its square. Use Exception to handle any unexpected errors
try:
    num = int(input("Enter a number: "))
    print("Square:", num ** 2)
except Exception as e:
    print("An error occurred:", e)
finally:
    print("Program Completed")

# 9.Custom Error Message
# If the user enters a negative age, raise a ValueError with a custom message: "Age cannot be negative!".
try:
    age = int(input("Enter your age: "))
    if age < 0:
        raise ValueError("Age cannot be negative!")
    print("Your age is:", age)
except ValueError as e:
    print("Error:", e)
finally:
    print("Program Completed")



# 10.Safe Calculator
# Create a simple calculator (add, subtract, multiply, divide) that takes input from the user. Handle errors like invalid input, division by zero, etc.
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operator = input("Enter operation (+, -, *, /): ")

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2
    else:
        raise ValueError("Invalid operator entered!")

    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
except ValueError as e:
    print("Error:", e)
except Exception as e:
    print("Unexpected Error:", e)
finally:
    print("Program Completed")





