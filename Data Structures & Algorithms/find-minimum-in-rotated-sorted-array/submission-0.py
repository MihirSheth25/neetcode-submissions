class Solution:
    def findMin(self, nums: List[int]) -> int:
        # mid > r second half
        # mid < r first half

        l, r= 0, len(nums) - 1

        while l < r:
            mid = (l + r - 1) // 2
            if nums[mid] > nums[r]:
                l = mid + 1
            elif nums[mid] < nums[r]:
                r = mid
                
        return nums[l]
