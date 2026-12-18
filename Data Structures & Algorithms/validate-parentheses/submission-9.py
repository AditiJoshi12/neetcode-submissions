class Solution:
    def isValid(self, s: str) -> bool:
        parans = {'(': ')', '{': '}', '[': ']'}

        stack = []

        for c in s:
            if c in parans:
                stack.append(c)
            else:
                if not stack or parans[stack[-1]] != c:
                    return False
                stack.pop()

        return not stack
            