class Invalidageerror(Exception):
    pass


try:
    age = 15
    if age<18:
        raise Invalidageerror("Enter a valid age")
finally:
    print("Program run successfully")
