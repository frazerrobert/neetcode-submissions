class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {
            '(': ')',
            '{': '}',
            '[': ']'
        }

        stack = []

        for char in s:
            if char in mapping:
                stack.append(char)
            else:
                if not stack or mapping[stack[-1]] != char:
                    return False
                
                stack.pop()

        return len(stack) == 0

    # T: O(N)
    # S: O(N)
                    
        
