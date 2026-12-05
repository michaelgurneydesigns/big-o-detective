"""Big O Detective. Run with python3 big_o_detective.py."""

import random
from time import perf_counter

# Part 1. For a list, n means the number of items.
# A. O(1): data[0] goes straight to the first slot regardless of list length.
# B. O(n): the loop checks each of the n items once for a match.
# C. O(n²): each of the n choices for i goes with all n choices for j.
# D. O(log n): each trip through the loop halves the number until it reaches 1 or less.
# E. O(n log n) worst case: sorting takes O(n log n), which grows faster
#    than adding the numbers with sum (O(n)) or reading the first slot (O(1)).


def count_pairs_nested(numbers, target):
    """Count each pair of different positions once, using two loops."""
    pairs = 0
    for first in range(len(numbers)):
        # Start one spot to the right to avoid counting a pair twice.
        for second in range(first + 1, len(numbers)):
            if numbers[first] + numbers[second] == target:
                pairs += 1
    return pairs


def count_pairs_dictionary(numbers, target):
    """Count pairs in one pass by remembering how often each number appeared."""
    seen = {}
    pairs = 0
    for number in numbers:
        needed = target - number
        # Each earlier copy of needed makes one pair with this number.
        pairs += seen.get(needed, 0)
        # Record this number after counting so it cannot pair with itself.
        seen[number] = seen.get(number, 0) + 1
    return pairs


def benchmark():
    generator = random.Random(42)
    target = 100
    print("List size | Matching pairs | Nested loops (s) | Dictionary (s)")
    for size in (1000, 5000, 10000):
        numbers = [generator.randint(0, 100) for _ in range(size)]

        start = perf_counter()
        nested_count = count_pairs_nested(numbers, target)
        nested_seconds = perf_counter() - start

        start = perf_counter()
        dictionary_count = count_pairs_dictionary(numbers, target)
        dictionary_seconds = perf_counter() - start

        assert nested_count == dictionary_count, "Pair counts disagree"
        print(f"{size:9,d} | {nested_count:14,d} | {nested_seconds:16.6f} | {dictionary_seconds:14.6f}")


if __name__ == "__main__":
    benchmark()
# List size | Matching pairs | Nested loops (s) | Dictionary (s)
#     1,000 |          4,893 |         0.012002 |       0.000100
#     5,000 |        123,959 |         0.294424 |       0.000304
#    10,000 |        495,398 |         1.171052 |       0.000569

# cannot determine when run has been completed