class Solution:
    def isValid(self, s: str) -> bool:
        charStack = []
        charMap = {")" : "(", "]" : "[", "}" : "{"}

        for c in s:
            if c in charMap:
                if charStack and charStack[-1] == charMap[c]:
                    charStack.pop()
                else:
                    return False

            else:
                charStack.append(c)

        return True if not charStack else False
