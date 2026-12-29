# MultiProcessing CPU bound task
# Scenario calculation
import multiprocessing as mp
import sys
import math
import time

sys.set_int_max_str_digits(100000)

def count_factorial(number):
    result = math.factorial(number)
    print(f"factorial of a {number} is {result}")
    return result
if __name__=='__main__':
    number = [100,200,300]
    start_time = time.time()
    with mp.Pool() as pool:
        p = pool.map(count_factorial,number)
    end_time=time.time()
    print("results:", p)
    print("time taken",end_time-start_time)
