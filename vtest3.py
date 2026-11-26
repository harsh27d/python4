age = 10
try:
    if age <18:
        raise ValueError("no permit ")
except ValueError as e:
    print("error ",e)
else:
    print("Access granted")