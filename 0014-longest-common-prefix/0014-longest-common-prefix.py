class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        pstr=strs[0]
        for i in range(1,len(strs)):
            while strs[i].find(pstr)!=0:
                pstr=pstr[:-1]
            if pstr=="":
                return ""
        return pstr