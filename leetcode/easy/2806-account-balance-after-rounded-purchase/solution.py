class Solution(object):
    def accountBalanceAfterPurchase(self, purchaseAmount):
        roundedamount = ((purchaseAmount+5)//10)*10
        return 100 - roundedamount
        """
        :type purchaseAmount: int
        :rtype: int
        """
        