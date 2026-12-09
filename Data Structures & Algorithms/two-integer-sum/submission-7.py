class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        countI = {}
        for x in range(len(nums)):
            diff = target - nums[x]
            if diff in countI:
                return [countI[diff], x]
            countI[nums[x]] = x
        return result
