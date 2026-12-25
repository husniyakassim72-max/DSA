
class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:

        result = []

        for num in arr2:
            for x in arr1:
                if x == num:
                    result.append(x)

        remaining = []

        for x in arr1:
            if x not in arr2:
                remaining.append(x)

        remaining.sort()

        return result + remaining
