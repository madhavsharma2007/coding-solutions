class Solution(object):
    def isSameAfterReversals(self, num):
        a = int(str(abs(num))[::-1])

        if(num == int(str(abs(a))[::-1])):
            return True
        else:
            return False
        """
        :type num: int
        :rtype: bool
        """
        