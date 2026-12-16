


def first_unique_char(s: str) -> int:
    # implementation usiing hashmap
    frequency_tracker = {} #guarenteese the insertion order
    for i, char in enumerate(s):
        if not char in frequency_tracker:
            frequency_tracker[char] = [i, 0]
        frequency_tracker[char][1] = frequency_tracker.get(char)[1] + 1

    for char_key in frequency_tracker:
        frequency = frequency_tracker[char_key]
        if frequency[1] < 2:
            return frequency[0]

    return -1

ans = first_unique_char("")

print(ans)