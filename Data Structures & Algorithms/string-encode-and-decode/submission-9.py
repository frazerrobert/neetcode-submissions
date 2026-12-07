class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join(f'{len(s)}#{s}#' for s in strs)

    def decode(self, s: str) -> List[str]:
        strs = []

        l, r = 0, 0
        while(r < len(s)):
            while s[r].isnumeric():
                r += 1

            length = int(s[l:r])

            string = s[r + 1 : r + 1 + length]
            strs.append(string)

            r = r + length + 2
            l = r

        return strs


    # T: O(M) - M is the total length of all strings
    # S: O(M)
        