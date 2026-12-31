class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height)-1
        area = 0
        while l < r:
            width = r-l
            a = width * min(height[l], height[r])
            area = max(a, area)
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return area

        