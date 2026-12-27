class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows == 1 or numRows >= len(s):
            return s
        zig=[""]*numRows
        dirt=1
        currow=0
        for i in s:
            zig[currow]+=i
            if currow==0:
                dirt=1
            elif currow==numRows-1:
                dirt=-1
            currow+=dirt
        return "".join(zig)
