class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for x in range(len(nums) - 1):
            i, j = nums[x], nums[x+1]
            if i != j:
                continue
            elif i == j:
                return True
        return False
