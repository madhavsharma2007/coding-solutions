class Solution(object):
    def categorizeBox(self, length, width, height, mass):
        volume = length * width * height

        isBulky = (
            length >= 10000 or
            width >= 10000 or
            height >= 10000 or
            volume >= 1000000000
        )
        
        isHeavy = (mass >= 100)

        if isHeavy and isBulky:
            return "Both"
        if isHeavy:
            return "Heavy"
        if isBulky:
            return "Bulky"
        return "Neither"


        """
        :type length: int
        :type width: int
        :type height: int
        :type mass: int
        :rtype: str
        """
        