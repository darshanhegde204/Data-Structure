numbers = [5, 8, 14, 19, 27, 33, 42]
key = 33

low = 0
high = len(numbers) - 1

while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == key:
        print(f"Key {key} found at index {mid}.")
        break
    elif numbers[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
else:
    print(f"Key {key} not found in the array.")