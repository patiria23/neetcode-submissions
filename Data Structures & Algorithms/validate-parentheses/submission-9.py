class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {')': '(', '}': '{', ']':'['}

        # walking through the string 1 char at a time
        # if its an open bracket, add to stack
        # if its a close bracket, top of the stack should have an open bracket
        # if they match then good, if not, return false
        stack = []
        for c in s:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        return True if not stack else False



        