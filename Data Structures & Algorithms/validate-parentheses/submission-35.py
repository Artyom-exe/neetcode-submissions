class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {')':'(', ']':'[', '}':'{'}
        opens = set('([{')
        stack = []

        for c in s:
            if c in opens:
                stack.append(c)
            elif c in closeToOpen:
                if not stack or stack[-1] != closeToOpen[c]:
                    return False
                stack.pop()
        return True if not stack else False