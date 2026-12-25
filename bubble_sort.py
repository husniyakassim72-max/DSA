
n = int(input())
a = list(map(int, input().split()))

numSwaps = 0

for i in range(n):
    for j in range(n - 1):

        if a[j] > a[j + 1]:

            temp = a[j]
            a[j] = a[j + 1]
            a[j + 1] = temp

            numSwaps += 1

print("Array is sorted in", numSwaps, "swaps.")
print("First Element:", a[0])
print("Last Element:", a[-1])
