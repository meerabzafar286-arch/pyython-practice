
method = input("Enter which method you want to use:*,-,+,*,%,/:  ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if method == "+":
    print("The sum of the numbers is: ", num1 + num2)
elif method == "-":
    print("The difference of the numbers is: ", num1 - num2)
elif method == "*":
     print("The multiplication of the numbers is: ", num1 * num2)
elif method == "/":
    print("The division of the numbers is: ", num1 / num2)
elif method == "%":
    print("The modulo of the numbers is: ", num1 % num2)
else:
    print("Invalid input")