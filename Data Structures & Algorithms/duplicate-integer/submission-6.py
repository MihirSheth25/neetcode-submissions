class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = set()
        n = len(nums)
        for i in range(n):
            if nums[i] in hashset:
                return True
            hashset.add(nums[i])
        return False