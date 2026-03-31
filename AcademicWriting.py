import random
import time
import sys
import csv

sys.setrecursionlimit(1000000)

# =========================================================
# Sorting algorithms
# =========================================================

def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


def selection_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if a[j] < a[min_index]:
                min_index = j
        a[i], a[min_index] = a[min_index], a[i]
    return a


def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr):
    if len(arr) <= 1:
        return arr[:]

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr):
    a = arr[:]
    quick_sort_helper(a, 0, len(a) - 1)
    return a


def quick_sort_helper(a, low, high):
    if low < high:
        pivot_index = randomized_partition(a, low, high)
        quick_sort_helper(a, low, pivot_index - 1)
        quick_sort_helper(a, pivot_index + 1, high)


def randomized_partition(a, low, high):
    pivot_index = random.randint(low, high)
    a[pivot_index], a[high] = a[high], a[pivot_index]
    return partition(a, low, high)


def partition(a, low, high):
    pivot = a[high]
    i = low - 1

    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]

    a[i + 1], a[high] = a[high], a[i + 1]
    return i + 1


def heap_sort(arr):
    a = arr[:]
    n = len(a)

    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)

    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(a, i, 0)

    return a


def heapify(a, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and a[left] > a[largest]:
        largest = left

    if right < n and a[right] > a[largest]:
        largest = right

    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)


def counting_sort(arr):
    if len(arr) == 0:
        return []

    min_value = min(arr)
    max_value = max(arr)

    if not isinstance(min_value, int) or not isinstance(max_value, int):
        raise ValueError("Counting Sort works only for integers")

    if max_value - min_value > 1000000:
        raise ValueError("Range too large for Counting Sort")

    offset = -min_value
    count = [0] * (max_value - min_value + 1)

    for value in arr:
        count[value + offset] += 1

    result = []
    for i in range(len(count)):
        if count[i] > 0:
            result.extend([i - offset] * count[i])

    return result


def timsort_builtin(arr):
    return sorted(arr)


# =========================================================
# Data generators
# =========================================================

def generate_random_list(n):
    return [random.randint(0, n * 10) for _ in range(n)]


def generate_sorted_list(n):
    return list(range(n))


def generate_reverse_sorted_list(n):
    return list(range(n, 0, -1))


def generate_almost_sorted_list(n):
    a = list(range(n))
    swaps = max(1, n // 50)
    for _ in range(swaps):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        a[i], a[j] = a[j], a[i]
    return a


def generate_half_sorted_list(n):
    first_half = list(range(n // 2))
    second_half = [random.randint(0, n * 10) for _ in range(n - n // 2)]
    return first_half + second_half


def generate_few_distinct_values_list(n):
    values = [0, 1, 2, 3, 4]
    return [random.choice(values) for _ in range(n)]


def generate_float_list(n):
    return [random.uniform(0, n * 10) for _ in range(n)]


def generate_string_list(n):
    return ["".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=5)) for _ in range(n)]


# =========================================================
# Helpers
# =========================================================

def is_sorted(a):
    for i in range(len(a) - 1):
        if a[i] > a[i + 1]:
            return False
    return True


def measure_time(sort_function, data):
    start = time.perf_counter()
    result = sort_function(data)
    end = time.perf_counter()
    return end - start, result


def average_time(sort_function, data, repeats=3):
    total = 0
    final_result = None

    for _ in range(repeats):
        elapsed, result = measure_time(sort_function, data)
        total += elapsed
        final_result = result

    return total / repeats, final_result


def format_seconds(x):
    return f"{x:.6f}"


# =========================================================
# Experiment configuration
# =========================================================

sorting_algorithms = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort,
    "Counting Sort": counting_sort,
    "Python sorted()": timsort_builtin
}

integer_test_cases = {
    "Random": generate_random_list,
    "Sorted": generate_sorted_list,
    "Reverse Sorted": generate_reverse_sorted_list,
    "Almost Sorted": generate_almost_sorted_list,
    "Half Sorted": generate_half_sorted_list,
    "Few Distinct Values": generate_few_distinct_values_list
}

float_test_cases = {
    "Random Floats": generate_float_list
}

string_test_cases = {
    "Random Strings": generate_string_list
}

slow_algorithms = {
    "Bubble Sort",
    "Selection Sort",
    "Insertion Sort"
}

# sizes for all algorithms
general_sizes = [20, 50, 100, 500, 1000, 5000, 10000, 20000, 50000, 100000, 200000, 500000, 1000000]

# maximum sizes allowed for slow O(n^2) algorithms
slow_algorithm_limit = {
    "Bubble Sort": 5000,
    "Selection Sort": 5000,
    "Insertion Sort": 10000
}

# number of repetitions
def get_repeats(n):
    if n <= 1000:
        return 5
    if n <= 100000:
        return 3
    return 1


# =========================================================
# Run experiments
# =========================================================

def run_integer_tests(results):
    print("\n" + "=" * 110)
    print("INTEGER LIST TESTS")
    print("=" * 110)

    for case_name, generator in integer_test_cases.items():
        print("\n" + "-" * 110)
        print("CASE:", case_name)
        print("-" * 110)
        print(f"{'Algorithm':<20} {'n':<12} {'Time (s)':<15} {'Correct':<10} {'Status'}")
        print("-" * 110)

        for n in general_sizes:
            data = generator(n)

            for algorithm_name, algorithm_function in sorting_algorithms.items():
                if algorithm_name in slow_algorithms and n > slow_algorithm_limit[algorithm_name]:
                    print(f"{algorithm_name:<20} {n:<12} {'-':<15} {'-':<10} skipped (too slow)")
                    results.append([case_name, "integers", n, algorithm_name, "", "", "skipped (too slow)"])
                    continue

                repeats = get_repeats(n)

                try:
                    elapsed, result = average_time(algorithm_function, data, repeats)
                    correct = is_sorted(result)
                    print(f"{algorithm_name:<20} {n:<12} {format_seconds(elapsed):<15} {str(correct):<10} ok")
                    results.append([case_name, "integers", n, algorithm_name, elapsed, correct, "ok"])
                except Exception as e:
                    print(f"{algorithm_name:<20} {n:<12} {'ERROR':<15} {'-':<10} {str(e)}")
                    results.append([case_name, "integers", n, algorithm_name, "", "", str(e)])


def run_float_tests(results):
    print("\n" + "=" * 110)
    print("FLOAT LIST TESTS")
    print("=" * 110)

    for case_name, generator in float_test_cases.items():
        print("\n" + "-" * 110)
        print("CASE:", case_name)
        print("-" * 110)
        print(f"{'Algorithm':<20} {'n':<12} {'Time (s)':<15} {'Correct':<10} {'Status'}")
        print("-" * 110)

        for n in general_sizes:
            data = generator(n)

            for algorithm_name, algorithm_function in sorting_algorithms.items():
                if algorithm_name == "Counting Sort":
                    print(f"{algorithm_name:<20} {n:<12} {'-':<15} {'-':<10} skipped (integers only)")
                    results.append([case_name, "floats", n, algorithm_name, "", "", "skipped (integers only)"])
                    continue

                if algorithm_name in slow_algorithms and n > slow_algorithm_limit[algorithm_name]:
                    print(f"{algorithm_name:<20} {n:<12} {'-':<15} {'-':<10} skipped (too slow)")
                    results.append([case_name, "floats", n, algorithm_name, "", "", "skipped (too slow)"])
                    continue

                repeats = get_repeats(n)

                try:
                    elapsed, result = average_time(algorithm_function, data, repeats)
                    correct = is_sorted(result)
                    print(f"{algorithm_name:<20} {n:<12} {format_seconds(elapsed):<15} {str(correct):<10} ok")
                    results.append([case_name, "floats", n, algorithm_name, elapsed, correct, "ok"])
                except Exception as e:
                    print(f"{algorithm_name:<20} {n:<12} {'ERROR':<15} {'-':<10} {str(e)}")
                    results.append([case_name, "floats", n, algorithm_name, "", "", str(e)])


def run_string_tests(results):
    print("\n" + "=" * 110)
    print("STRING LIST TESTS")
    print("=" * 110)

    for case_name, generator in string_test_cases.items():
        print("\n" + "-" * 110)
        print("CASE:", case_name)
        print("-" * 110)
        print(f"{'Algorithm':<20} {'n':<12} {'Time (s)':<15} {'Correct':<10} {'Status'}")
        print("-" * 110)

        for n in [20, 50, 100, 500, 1000, 5000, 10000, 20000, 50000, 100000]:
            data = generator(n)

            for algorithm_name, algorithm_function in sorting_algorithms.items():
                if algorithm_name == "Counting Sort":
                    print(f"{algorithm_name:<20} {n:<12} {'-':<15} {'-':<10} skipped (integers only)")
                    results.append([case_name, "strings", n, algorithm_name, "", "", "skipped (integers only)"])
                    continue

                if algorithm_name in slow_algorithms and n > slow_algorithm_limit[algorithm_name]:
                    print(f"{algorithm_name:<20} {n:<12} {'-':<15} {'-':<10} skipped (too slow)")
                    results.append([case_name, "strings", n, algorithm_name, "", "", "skipped (too slow)"])
                    continue

                repeats = get_repeats(n)

                try:
                    elapsed, result = average_time(algorithm_function, data, repeats)
                    correct = is_sorted(result)
                    print(f"{algorithm_name:<20} {n:<12} {format_seconds(elapsed):<15} {str(correct):<10} ok")
                    results.append([case_name, "strings", n, algorithm_name, elapsed, correct, "ok"])
                except Exception as e:
                    print(f"{algorithm_name:<20} {n:<12} {'ERROR':<15} {'-':<10} {str(e)}")
                    results.append([case_name, "strings", n, algorithm_name, "", "", str(e)])


# =========================================================
# Save results
# =========================================================

def save_results_to_csv(results, filename="sorting_results.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Case", "Data Type", "n", "Algorithm", "Time (s)", "Correct", "Status"])
        writer.writerows(results)


# =========================================================
# Main
# =========================================================

def main():
    results = []

    print("=" * 110)
    print("EXPERIMENTAL COMPARISON OF SORTING ALGORITHMS")
    print("=" * 110)
    print("Algorithms included:")
    for name in sorting_algorithms:
        print("-", name)

    run_integer_tests(results)
    run_float_tests(results)
    run_string_tests(results)

    save_results_to_csv(results)

    print("\n" + "=" * 110)
    print("Experiments finished.")
    print("Results were saved in sorting_results.csv")
    print("=" * 110)


if __name__ == "__main__":
    main()