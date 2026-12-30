class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        def house_robber(nums):
            n = len(nums)
            if n == 1:
                return nums[0]
            dp = [0]*n
            dp[0] = nums[0]
            dp[1] = max(nums[0], nums[1])
            print(dp)
            for i in range(2, n):
                dp[i] = max(dp[i-1], nums[i] + dp[i-2])
            return dp[n-1]
        c1 = house_robber(nums[1:])
        c2  = house_robber(nums[:-1])
        return max(c1, c2)
            
        