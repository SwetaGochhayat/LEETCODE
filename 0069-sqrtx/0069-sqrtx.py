class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        lb=0
        ub=x
        sqrt=0
        while lb<=ub:
            mid=(lb+ub)//2 #parentheses is important
            if mid*mid==x:
                return mid
            elif mid*mid<x:
                sqrt=mid
                lb=mid+1
            else:
                ub=mid-1
        return sqrt