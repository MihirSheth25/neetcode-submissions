class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxA, l, r = 0, 0, len(heights) - 1

        while l < r:
            currA = (r - l) * min(heights[l], heights[r])
            maxA = max(maxA, currA)
            if heights[r] > heights[l]:
                l += 1
            elif heights[r] < heights[l]:
                r -= 1
            else:
                l, r = l + 1, r - 1

        return maxA
