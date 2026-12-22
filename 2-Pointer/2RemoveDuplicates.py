class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 0
        unique = 1
        j = 1
        n = len(nums)

        while j < n:
            if nums[j] == nums[j - 1]:
                j += 1
                continue

            nums[i + 1] = nums[j]
            i += 1
            unique += 1
            j += 1

        return unique


        print(nums[:unique])

# nums = [1, 2, 3, 2, 3]
# unique = 3
# nums[:unique]--------------->>>> list[start:end]
# Python interprets it as:
# nums[0:3]