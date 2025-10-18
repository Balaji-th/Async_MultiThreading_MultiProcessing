import time
import threading
import multiprocessing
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

def sequential_execution():
    start_time = time.time()

    method1()
    method2()
    method3()

    end_time = time.time()
    print(f"Sequential Execution Time: {end_time - start_time} seconds")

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

def multiprocessing_execution():
    start_time = time.time()

    with multiprocessing.Pool(processes=3) as pool:
        results1 = pool.apply_async(method1)
        results2 = pool.apply_async(method2)
        results3 = pool.apply_async(method3)

        # Wait for all processes to finish
        results1.get()
        results2.get()
        results3.get()

    end_time = time.time()
    print(f"Multiprocessing Execution Time: {end_time - start_time} seconds")

if __name__ == "__main__":
    sequential_execution()
    multithreading_execution()
    multiprocessing_execution()