class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        if target in nums:
            index=nums.index(target)
            return index
        if nums[0]>target:
            return 0
        for i in range(len(nums)-1):
            if nums[i]<target and nums[i+1]>target:
                return i+1
        return len(nums)
            