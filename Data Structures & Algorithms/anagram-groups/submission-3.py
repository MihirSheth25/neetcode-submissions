class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        countS = defaultdict(
            list
        )  # dictionary that initializes with a list for a key that doesn't exist

        for s in strs:
            countC = [0] * 26

            for c in s:
                countC[ord(c) - ord("a")] += 1

            countS[tuple(countC)].append(s)

        return list(countS.values())
