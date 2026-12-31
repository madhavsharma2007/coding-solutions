class Solution(object):
    def findNonMinOrMax(self, nums):
        a = max(nums)
        b = min(nums)
        for i in  nums:
            if (i != a and i !=b):
                return i
            return -1
                
        