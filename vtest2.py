print("This is program to demonstrate the try code")
print("This is normal print statement")
try:
    num = int(input("Enter a number: "))
    result= 100/num
    print(result)
# except ValueError:
#     print("Please enter a valid integer")
# except ZeroDivisionError:
#     print("You cannot divide by zero")
# else:
#     print("Program executed successfuly")

finally:
    print("This is mandatory block")