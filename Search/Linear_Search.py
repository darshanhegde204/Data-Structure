numbers = [14, 27, 8, 42, 19, 33, 5]
key = 42

for i in range(len(numbers)):
    if numbers[i] == key:
        print(f"Key {key} found at index {i}.")
        break
else:
    print(f"Key {key} not found in the array.")