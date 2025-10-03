# Multithreading with THread Pool Executor

from concurrent.futures import ThreadPoolExecutor
import time

def print_numbers(number):
        time.sleep(2)
        return f"Number: {number}"
    
number =[1, 2, 3, 4, 5,6, 7, 8, 9, 0, 1, 2, 3]

with ThreadPoolExecutor(max_workers=2) as executor:
    results = executor.map(print_numbers, number)
    
for result in results:
    print(result)