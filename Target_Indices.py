
nums = list(map(int, input("Enter numbers: ").split()))

target = int(input("Enter target: "))

nums.sort()

answer = []

for i in range(len(nums)):

    if nums[i] == target:
        answer.append(i)

print("Sorted array:", nums)
print("Target indices:", answer)
