"""Basic searching and sorting algorithms.

Run this file directly to see example output.
"""


def linear_search(items, target):
    """Return the index of target, or -1 when it is not present."""
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1


def binary_search(items, target):
    """Search a sorted list and return the matching index or -1."""
    left = 0
    right = len(items) - 1

    while left <= right:
        middle = (left + right) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


def bubble_sort(items):
    """Return a sorted copy using the bubble sort algorithm."""
    result = list(items)
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


if __name__ == "__main__":
    numbers = [7, 2, 9, 1, 5]
    ordered = bubble_sort(numbers)
    print("Sorted:", ordered)
    print("Linear search for 9:", linear_search(numbers, 9))
    print("Binary search for 5:", binary_search(ordered, 5))
