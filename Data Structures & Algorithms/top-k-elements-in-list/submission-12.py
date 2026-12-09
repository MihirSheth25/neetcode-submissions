class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countN = {} # number:count
        res = []
        for n in nums:
            countN[n] = 1 + countN.get(n, 0)
        sortedN = dict(sorted(countN.items(), key=lambda item: item[1], reverse=True))
        for key in sortedN:
            if len(res) < k:
                res.append(key)
        return res
