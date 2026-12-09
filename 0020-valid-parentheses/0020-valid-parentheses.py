class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack=[]
        for i in s:
            if i=='{' or i=='[' or i=='(':
                stack.append(i)
            else:
                if not stack:
                    return False
                x=stack.pop()
                if i=='}' and x!='{':
                    return False
                elif i==')' and x!='(':
                    return False
                elif i==']' and x!='[':
                    return False
                else:
                    pass
        return len(stack)==0
