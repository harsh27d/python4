import threading
def greet(name,age):
    print("Hello ", name)
    print("age is", age)

t1= threading.Thread(args=("Harsh",20),target=greet)
t1.start()
t1.join()