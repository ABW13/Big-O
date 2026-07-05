
#Function A- O(1) first item by index takes constant time regardless of the size of the list
def get_first(data):
    return data[0]
 
# Function B- O(n) - linear search through the list
def count_matches(data, target):
    count = 0
    for item in data:
        if item == target:
            count += 1
    return count

# Function C- O(n²) - nested loops to generate all pairs
def all_pairs(data):
    pairs = []
    for i in range(len(data)):
        for j in range(len(data)):
            pairs.append((data[i], data[j]))
    return pairs

# Function D- O(log n) - repeatedly divide n by 2 until it reaches 1
def mystery(n):
    count = 0
    while n > 1:
        n = n // 2
        count += 1
    return count

# Function E- O(n log n) - sorting the list and then iterating through it
def process(data):
    total = sum(data)           # Line 1
    sorted_data = sorted(data)  # Line 2
    first = data[0]             # Line 3
    return total, sorted_data, first

import time
import random

def has_duplicate_nested(data):
    """O(n²) - nested loop approach"""
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i] == data[j]:
                return True
    return False

def has_duplicate_sort(data):
    """O(n log n) - sorting approach"""
    sorted_data = sorted(data)
    for i in range(len(sorted_data) - 1):
        if sorted_data[i] == sorted_data[i + 1]:
            return True
    return False

def has_duplicate_set(data):
    """O(n) - set approach"""
    seen = set()
    for item in data:
        if item in seen:
            return True
        seen.add(item)
    return False

def benchmark(func, data):
    """Time how long a function takes to run."""
    start = time.time()
    result = func(data)
    end = time.time()
    return end - start

# Generate test data with no duplicates (worst case — must check everything)
sizes = [1000, 5000, 10000, 20000]

for size in sizes:
    data = list(range(size))        # No duplicates — forces full scan
    random.shuffle(data)            # Randomize order

    t1 = benchmark(has_duplicate_nested, data)
    t2 = benchmark(has_duplicate_sort, data)
    t3 = benchmark(has_duplicate_set, data)

    print(f"n={size:>6}  |  Nested: {t1:.4f}s  |  Sort: {t2:.4f}s  |  Set: {t3:.4f}s")
