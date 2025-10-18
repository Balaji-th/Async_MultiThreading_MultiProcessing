import time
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
    multiprocessing_execution()