'''
Multithreading
 
When to use multithreading

I/O Bond Tasks:
 Tasks that spend more time waiting for I/O Operations
 (E.g. File operations,Network requests).
 
Concurrent execution: 
 When you want to improve the throughput of your application by Performing
 multiple operations concurrently.
'''

import threading
import time

def print_numbers():
    for i in range(5):
        time.sleep(2)
        print(f"Number : {i}")
        
def print_letter():
    for letter in "abcde":
        time.sleep(2)
        print(f"Letter : {letter}")
        
#create 2 Threads
t1 = threading.Thread(target = print_numbers)
t2 = threading.Thread(target = print_letter)

 
t =  time.time()
# Start the threads
t1.start()
t2.start()

# Wait for the threads to complete
t1.join()
t2.join()

finished_time = time.time()-t
print(finished_time)

