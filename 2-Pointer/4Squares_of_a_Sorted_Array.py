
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

        # Case 1: No negative numbers
        if len(neg) == 0:
            return [x * x for x in pos]

        # Case 2: No positive numbers
        if len(pos) == 0:
            res = [x * x for x in neg]
            res.reverse()
            return res

        # Case 3: Both negative and positive numbers exist

        # Square negative numbers and reverse them
        neg = [x * x for x in neg][::-1]

        # Square positive numbers
        pos = [x * x for x in pos]

        # Find lengths of both arrays
        n = len(neg)
        m = len(pos)

        res = []

        i = j = 0

        # Merge both sorted arrays
        while i < n and j < m:
            if neg[i] <= pos[j]:
                res.append(neg[i])
                i += 1
            else:
                res.append(pos[j])
                j += 1

        # Copy remaining negative values
        while i < n:
            res.append(neg[i])
            i += 1

        # Copy remaining positive values
        while j < m:
            res.append(pos[j])
            j += 1

        return res


# Execute the code
if __name__ == "__main__":
    nums = [-4, -1, 0, 3, 10]

    solution = Solution()
    result = solution.sortedSquares(nums)

    print("Input:", nums)
    print("Output:", result)
