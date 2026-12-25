class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r, maxWat = 0, len(heights) - 1, 0

        while l < r:
            curWat = (r - l) * min(heights[l], heights[r])
            maxWat = max(maxWat, curWat)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
            
        return maxWat
