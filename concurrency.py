
import asyncio
import time


async def fetch_data(name: str, delay: int):
    print(f"Started: {name}")

    await asyncio.sleep(delay)

    print(f"Completed: {name}")

    return {"service": name}


async def sequential():
    start = time.perf_counter()

    await fetch_data("User", 2)
    await fetch_data("Documents", 3)
    await fetch_data("History", 1)

    print(f"Sequential: {time.perf_counter() - start:.2f}s")


async def concurrent():
    start = time.perf_counter()

    results = await asyncio.gather(
        fetch_data("User", 2),
        fetch_data("Documents", 3),
        fetch_data("History", 1)
    )

    print(results)
    print(f"Concurrent: {time.perf_counter() - start:.2f}s")


async def main():
    await sequential()
    await concurrent()


asyncio.run(main())
