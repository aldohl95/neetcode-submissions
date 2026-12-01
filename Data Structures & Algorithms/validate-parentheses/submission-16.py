class Solution:
    def isValid(self, s: str) -> bool:
        close = {'}':'{', ')':'(', ']':'['}
        stack = []

        for char in s:
            if char in close:
                if stack and close[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return True if not stack else False