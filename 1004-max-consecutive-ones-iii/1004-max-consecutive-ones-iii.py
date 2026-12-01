class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        max_length = 0
        zero_count = 0

        n = len(nums)

        for i in range(n):

            if nums[i] == 0:
                zero_count += 1
            while zero_count>k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            max_length = max(max_length, i - left +1)
        return max_length

        