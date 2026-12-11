
from typing import List

class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:

        neg = []
        pos = []

        # Separate negative and positive numbers
        for num in nums:
            if num < 0:
                neg.append(num)
            else:
                pos.append(num)

        # Square the negative numbers in reverse order
        neg = [x * x for x in neg[::-1]]

        # Square the positive numbers
        pos = [x * x for x in pos]

        # Merge both sorted arrays
        res = []
        i = 0
        j = 0

        while i < len(neg) and j < len(pos):
            if neg[i] <= pos[j]:
                res.append(neg[i])
                i += 1
            else:
                res.append(pos[j])
                j += 1

        # Add remaining elements
        res.extend(neg[i:])
        res.extend(pos[j:])

        return res


# Example
nums = [-4, -1, 0, 3, 10]

solution = Solution()
print(solution.sortedSquares(nums))
