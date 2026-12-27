
def countingSort(arr):
    result = [0] * 100

    for num in arr:
        result[num] += 1

    return result


# Test the code
arr = [1, 1, 3, 2, 1]

print(countingSort(arr))
