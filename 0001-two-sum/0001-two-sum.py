class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        indices=[]
        len=0
        for i in nums:
            len+=1
        for i in range(0,len):
            for j in range(i+1,len):
                if(nums[i]+nums[j]==target and i!=j):
                    indices.append(i)
                    indices.append(j)
        return indices
        