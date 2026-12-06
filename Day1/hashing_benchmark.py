
import timeit

sizes = [1_000, 10_000, 100_000, 1_000_000]

for n in sizes:
    numbers_list = list(range(n))
    numbers_set = set(numbers_list)

    target = -1
    repetitions = 100

    list_time = timeit.timeit(
        lambda: target in numbers_list,
        number=repetitions
    )

    set_time = timeit.timeit(
        lambda: target in numbers_set,
        number=repetitions
    )

    print(f"\nInput size: {n:,}")
    print(f"List lookup: {list_time:.8f} seconds")
    print(f"Set lookup:  {set_time:.8f} seconds")
    print(f"Speed ratio: {list_time / set_time:.2f}x")
