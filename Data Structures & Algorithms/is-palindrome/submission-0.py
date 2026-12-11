class Solution:
    def isPalindrome(self, s: str) -> bool:
        check = []

        for i in range(len(s)):
            if s[i].isalnum():
                check.append(s[i].lower())

        rev_check = []

        for i in range(len(check) - 1, -1, -1):
            rev_check.append(check[i])

        if check == rev_check:
            return True
        else:
            return False
