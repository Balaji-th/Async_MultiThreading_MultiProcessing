# Concurrency in Python

This repository demonstrates different ways to achieve concurrency in Python, including sequential execution, multithreading, multiprocessing, and asynchronous programming. Each approach has its own advantages and is suited for different types of tasks.

## Execution Models

### Sequential Execution

The `Seq_MulThread_MulProcessing.py` script includes a function for sequential execution, which serves as a baseline for performance comparison. In this model, tasks are executed one after another.

### Multithreading

The `multi_threading.py` and `Seq_MulThread_MulProcessing.py` scripts demonstrate the use of multithreading. This approach is useful for I/O-bound tasks where the program has to wait for external resources.

### Multiprocessing

The `multi-processing.py` and `Seq_MulThread_MulProcessing.py` scripts show how to use multiprocessing. This model is ideal for CPU-bound tasks as it leverages multiple CPU cores to run tasks in parallel.

### Asynchronous Programming

The `asynchronous.py` script provides an example of asynchronous programming using `asyncio`. This is another approach for handling I/O-bound tasks, allowing the program to remain responsive while waiting for operations to complete.

## Core Concepts

### Multithreading

Multithreading is a concurrency technique where multiple threads of execution exist within a single process. These threads share the same memory space, which allows for easy communication between them.

![Multithreading](https://jenkov.com/images/java-concurrency/concurrency-vs-parallelism-1.png)

- **Use Cases:** Best for I/O-bound tasks, such as network requests, file operations, or database queries. While one thread is waiting for an I/O operation to complete, other threads can continue to execute.

- **Global Interpreter Lock (GIL):** In CPython, the GIL is a mutex that protects access to Python objects, preventing multiple native threads from executing Python bytecodes at the same time. This means that even on a multi-core processor, only one thread can be executing Python code at any given moment. Because of the GIL, multithreading in Python does not provide true parallelism for CPU-bound tasks.

### Multiprocessing

Multiprocessing involves running multiple processes simultaneously. Each process has its own memory space and its own Python interpreter, which means they do not share memory by default.

![Multiprocessing](https://jenkov.com/images/java-concurrency/concurrency-vs-parallelism-2.png)

- **Use Cases:** Ideal for CPU-bound tasks that require heavy computation, such as data processing, scientific calculations, or video encoding. By using multiple processes, you can leverage multiple CPU cores to achieve true parallelism.

- **Communication:** Since processes do not share memory, communication between them (Inter-Process Communication or IPC) is more complex. Python's `multiprocessing` module provides mechanisms like `Queues`, `Pipes`, and `shared memory` to facilitate this.

## How to Run the Scripts

To run the scripts and see the different execution models in action, use the following commands:

```bash
# To see a comparison of sequential, multithreading, and multiprocessing
python Seq_MulThread_MulProcessing.py

# To run the multithreading example
python multi_threading.py

# To run the multiprocessing example
python multi-processing.py

# To run the asynchronous example
python asynchronous.py
```
