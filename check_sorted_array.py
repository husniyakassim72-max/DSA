
def isSorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False

    return True


# Test the code
arr = [10, 20, 30, 40, 50]

print(isSorted(arr))
