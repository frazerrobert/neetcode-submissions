from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:        
        char_counter = Counter(t)

        k = len(char_counter)

        target_count = 0
        min_string = ""

        l = 0
        for r, char in enumerate(s):
            char_counter[char] -= 1

            if char_counter[char] == 0:
                target_count += 1

            # if the goal is achieved we can try shrinking
            if target_count == k:
                while char_counter[s[l]] < 0:
                    char_counter[s[l]] += 1
                    l += 1

                if not min_string or (r - l + 1) < len(min_string):
                    min_string = s[l:r + 1]

        return min_string


        # T: O(N)
        # S: O(N)