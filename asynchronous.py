import asyncio
import time

async def counter():
    print("One")
    await asyncio.sleep(1)
    print("Two")

async def main():
    await asyncio.gather(counter(), counter(), counter())

if __name__ == "__main__":
    start_time = time.time()
    asyncio.run(main())
    
    end_time = time.time()
    print(f"Async Execution Time: {end_time - start_time} seconds")