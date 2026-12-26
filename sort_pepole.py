
from typing import List

class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:

        people = list(zip(heights, names))

        people.sort(reverse=True)

        result = []

        for height, name in people:
            result.append(name)

        return result
