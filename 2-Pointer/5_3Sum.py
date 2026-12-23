
from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()

        res = []
        n = len(nums)

        for i in range(n):

            # Skip duplicate values for i
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = n - 1

            while left < right:

                sum = nums[i] + nums[left] + nums[right]

                if sum == 0:

                    # Store the triplet
                    res.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    # Skip duplicate values on the left
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # Skip duplicate values on the right
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif sum < 0:
                    left += 1

                else:
                    right -= 1

        return res


# Execute the code
if __name__ == "__main__":

    nums = [-1, 0, 1, 2, -1, -4]

    solution = Solution()
    result = solution.threeSum(nums)

    print("Input:", nums)
    print("Output:", result)
