class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join(f'{len(s)}#{s}#' for s in strs)

    def decode(self, s: str) -> List[str]:
        strs = []


        print(s)

        l, r = 0, 0
        while(r < len(s)):
            while s[r].isnumeric():
                print("alpha")
                r += 1

            print(f'{l} -- {r} -- {s[l:r]}')
            length = int(s[l:r])


            string = s[r + 1: r + 1 + length]
            strs.append(string)
            l, r = r + 2 + length, r + 2 + length

        return strs


        