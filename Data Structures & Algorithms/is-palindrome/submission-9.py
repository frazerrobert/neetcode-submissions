class Solution:
    def isPalindrome(self, s: str) -> bool:
        def in_range(l, r):
            return l < len(s) and r >= 0

        def valid_char(char):
            return char.isalpha() or char.isnumeric()

        l, r = 0, len(s) - 1
        while(l < r):
            while(in_range(l, r) and not valid_char(s[l])):
                l += 1

            while(in_range(l, r) and not valid_char(s[r])):
                r -= 1

            if in_range(l, r) and s[l].lower() != s[r].lower():
                return False

            l += 1
            r -= 1

        return True

    # T: O(N)
    # S: O(1)