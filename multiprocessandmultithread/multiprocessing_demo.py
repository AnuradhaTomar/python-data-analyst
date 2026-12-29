### processes that run in parallel.
# CPU bounds task- tasks that are heavy on cPU usage(methematical opreations, data processing).
## Parallel execution - Multiple cores of the CPU.

import multiprocessing as mp
import time

def square_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"square: {i*i}")
        
def cube_numbers():
    for i in range(5):
        time.sleep(1.5)
        print(f"cube: {i*i*i}")

if __name__ =='__main__':
    p1 = mp.Process(target=square_numbers)
    p2 = mp.Process(target=cube_numbers)

    t1 = time.time()
    #start the thread
    p1.start()
    p2.start()
    #wait for the threads to complete
    p1.join()
    p2.join()
    time_final = time.time()-t1
    print(time_final)