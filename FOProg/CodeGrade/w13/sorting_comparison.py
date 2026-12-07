import time
from copy import deepcopy


def read_words(file_name):
    with open(file_name, "r") as file:
        words = [line.strip() for line in file if line.strip()]
    return words


def quicksort(numbers):
    if len(numbers) <= 1:
        return numbers

    pivot = numbers[len(numbers) // 2]

    left = [x for x in numbers if x < pivot]
    middle = [x for x in numbers if x == pivot]
    right = [x for x in numbers if x > pivot]

    return quicksort(left) + middle + quicksort(right)


def insertionSort(numbers):
    for i in range(1, len(numbers)):
        key = numbers[i]
        j = i - 1

        while j >= 0 and numbers[j] > key:
            numbers[j + 1] = numbers[j]
            j -= 1

        numbers[j + 1] = key

    return numbers


# Read words from the file
words = read_words("pseudo_words.txt")

# Create three independent copies
words1 = deepcopy(words)
words2 = deepcopy(words)
words3 = deepcopy(words)

# Measure sorted()
start = time.time()
sorted_words = sorted(words1)
end = time.time()
print(f"Time taken by sorted(): {end - start:.6f} seconds")

# Measure quicksort()
start = time.time()
quicksort_words = quicksort(words2)
end = time.time()
print(f"Time taken by quicksort(): {end - start:.6f} seconds")

# Measure insertionSort()
start = time.time()
insertionSort(words3)
end = time.time()
print(f"Time taken by insertionSort(): {end - start:.6f} seconds")