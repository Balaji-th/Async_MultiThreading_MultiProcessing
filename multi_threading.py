import time
import threading

LOOP_LENGTH = 100000000

def method1():
    for _ in range(1, LOOP_LENGTH):
        pass

def method2():
    for _ in range(1, LOOP_LENGTH):
        pass

def method3():
    for _ in range(1, LOOP_LENGTH):
        pass

def multithreading_execution():
    start_time = time.time()

    # Create threads for each method
    thread1 = threading.Thread(target=method1)
    thread2 = threading.Thread(target=method2)
    thread3 = threading.Thread(target=method3)

    # Start the threads
    thread1.start()
    thread2.start()
    thread3.start()

    # Wait for all threads to finish
    thread1.join()
    thread2.join()
    thread3.join()

    end_time = time.time()
    print(f"Multithreading Execution Time: {end_time - start_time} seconds")

if __name__ == "__main__":
    multithreading_execution()
    