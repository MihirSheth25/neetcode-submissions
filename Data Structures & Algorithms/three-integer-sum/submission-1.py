class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        sortN = sorted(nums)
        print(sortN)

        for i in range(len(sortN) - 2):
            if sortN[i] > 0:
                break
            if i > 0 and sortN[i] == sortN[i - 1]:
                continue
            j = i + 1
            k = len(sortN) - 1
            while j < k:
                if sortN[i] + sortN[j] + sortN[k] == 0:
                    res.append([sortN[i], sortN[j], sortN[k]])
                    j += 1
                    k -= 1
                    while j < k and sortN[j] == sortN[j - 1]:
                        j += 1
                elif sortN[i] + sortN[j] + sortN[k] < 0:
                    j += 1
                elif sortN[i] + sortN[j] + sortN[k] > 0:
                    k -= 1
        return res
