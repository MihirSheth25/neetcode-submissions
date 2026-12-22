class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numMap = {}

        for i, n in enumerate(nums):
            checker = target - n
            if checker in numMap:
                return[numMap[checker], i]
            numMap[n] = i
