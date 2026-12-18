class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for i in range(len(s)):
            if (s[i] in ['(', '{', '[']):
                stack.append(s[i])
            else:
                if (len(stack)==0):
                    return False
                
                bracket = stack.pop()
                cond1 = (s[i]==')') and (bracket=='(')
                cond2 = (s[i]=='}') and (bracket=='{')
                cond3 = (s[i]==']') and (bracket=='[')

                if (cond1 or cond2 or cond3):
                    continue
                else:
                    return False

        if (len(stack)>0):
            return False

        return True