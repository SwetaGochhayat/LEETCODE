class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        m=len(matrix)
        n=len(matrix[0])-1
        low=0
        high=m-1
        while low<=high:
            mid=(low+high)//2
            if matrix[mid][0] <= target <= matrix[mid][n]:
                l=0
                h=n
                while l<=h:
                    mid1=(l+h)//2
                    if target==matrix[mid][mid1]:
                        return True
                    elif matrix[mid][mid1]>target:
                        h=mid1-1
                    else:
                        l=mid1+1
                return False
            elif target<matrix[mid][0]:
                high=mid-1
            else:
                low=mid+1
        return False