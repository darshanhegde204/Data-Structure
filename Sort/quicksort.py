sample = [34, 7, 23, 32, 5, 62]


def quicksort(arr: list[int], low: int = 0, high: int | None = None) -> list[int]:
    """Sort a list in place using Quick Sort and return it."""
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_index = _partition(arr, low, high)
        quicksort(arr, low, pivot_index - 1)
        quicksort(arr, pivot_index + 1, high)

    return arr


def _partition(arr: list[int], low: int, high: int) -> int:
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


sorted_sample = quicksort(sample)
print(sorted_sample)