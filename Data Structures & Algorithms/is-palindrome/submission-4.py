class Solution:
    def isPalindrome(self, s: str) -> bool:


        l, r = 0, len(s) - 1
        while(l < r):

            while(l < len(s) and not s[l].isalpha() and not s[l].isnumeric()):
                l += 1

            while(r > 0 and not s[r].isalpha() and not s[r].isnumeric()):
                r -= 1

            if l< len(s) and r >0 and s[l].lower() != s[r].lower():
                return False

            l += 1
            r -= 1

        return True

            


        