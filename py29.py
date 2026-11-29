import threading

def numbers():
    for i in range(1, 6):
        print(i)

t1 = threading.Thread(target=numbers)
t1.start()
t1.join()