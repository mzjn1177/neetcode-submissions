from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        corresponding = {
            '(' : ')',
            '{' : '}',
            '[' : ']'
            }
        
        stack =  deque()

        for x in s:
            if x in corresponding.keys():
                stack.append(x)
            else:
                if not stack:
                    return False
                if corresponding[stack[-1]] != x:
                    return False
                stack.pop()
        return len(stack) == 0