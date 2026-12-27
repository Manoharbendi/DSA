from typing import List

class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:

        # Sort the array
        nums.sort()

        n = len(nums)

        # Initialize the closest sum
        result = nums[0] + nums[1] + nums[2]

        for i in range(n - 2):

            # Skip duplicate values for i
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Initialize two pointers
            left = i + 1
            right = n - 1

            while left < right:

                # Calculate the current sum
                sum = nums[i] + nums[left] + nums[right]

                # Calculate the differences
                diff = abs(sum - target)
                min_diff = abs(result - target)

                # Update the closest sum
                if diff < min_diff:
                    result = sum

                # Move the left pointer
                if sum < target:
                    left += 1

                # Move the right pointer
                elif sum > target:
                    right -= 1

                # Exact target found
                else:
                    return sum

        return result




# Execute the code
if __name__ == "__main__":

    nums = [-1, 2, 1, -4]
    target = 1

    solution = Solution()
    result = solution.threeSumClosest(nums, target)

    print("Input:", nums)
    print("Target:", target)
    print("Output:", result)