class Solution(object):
    def countOdds(self, low, high):
        count = 0
        for i in range(low,high+1):
            if i % 2 != 0:
                count+= 1
        return count

        