class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        pStack = []
        pMap = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in pMap:
                if pStack and pStack[-1] == pMap[c]:
                    pStack.pop()
                else:
                    return False

            else:
                pStack.append(c)

        return True if not pStack else False
