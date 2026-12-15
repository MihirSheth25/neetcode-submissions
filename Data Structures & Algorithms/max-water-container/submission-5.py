class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxW, l, r = 0, 0, len(heights) - 1

        while l < r:
            currW = (r - l) * min(heights[l], heights[r])
            maxW = max(maxW, currW)

            if heights[l] < heights[r]:
                prevHl = heights[l]
                l += 1
                while l < r and heights[l] < prevHl:
                    l += 1

            elif heights[l] > heights[r]:
                prevHr = heights[r]
                r -= 1
                while l < r and heights[r] < prevHr:
                    r -= 1

            else:
                l, r = l + 1, r - 1

        return maxW
