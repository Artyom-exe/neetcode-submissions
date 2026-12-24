class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = {')':'(', ']':'[', '}':'{'}
        opens = set('([{')

        for c in s:
            if c in opens:
                stack.append(c)
            elif c in closeToOpen:
                if not stack or stack[-1] != closeToOpen[c]:
                    return False 
                stack.pop()
        return len(stack) == 0