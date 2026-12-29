### Multithreading
## When to use Multithreading
### I/O bounds tasks: Tasks that spends more time waiting for I/O operations (file operations,network request).
#Multithreading (consurrent execution): when you want to improve the throughput of your application by operating multiple opertaions concurrently.

import threading
import time

def print_numbers():
    for i in range(5):
        time.sleep(2)
        print(f"number: {i}")
        
def print_letter():
    for i in "abcde":
        time.sleep(2)
        print(f"letter: {i}")

th1 = threading.Thread(target=print_numbers)
th2 = threading.Thread(target=print_letter)

t1 = time.time()
#start the thread
th1.start()
th2.start()
#wait for the threads to complete
th1.join()
th2.join()
time_final = time.time()-t1
print(time_final)
