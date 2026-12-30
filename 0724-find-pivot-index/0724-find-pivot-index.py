class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n = len(nums)
        s = sum(nums)
        left_sum = 0
        for i in range(n):
            right_sum = s-left_sum-nums[i]
            if right_sum == left_sum:
                return i
            left_sum += nums[i]
        return -1