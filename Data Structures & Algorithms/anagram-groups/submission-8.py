from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        def count_key(s):
            counter = [0]*26
            for char in s:
                idx = ord(char) - ord('a')
                counter[idx] += 1
            return ','.join([str(count) for count in counter])

        anagram_map = defaultdict(list)
        for s in strs:
            key = count_key(s)
            anagram_map[key].append(s)


        return list(anagram_map.values())

        