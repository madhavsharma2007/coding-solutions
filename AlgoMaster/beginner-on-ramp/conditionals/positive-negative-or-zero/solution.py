class Solution:
    def classify(self, n: int) -> str:
        if(n == 0):
            return "Zero"
        elif(n > 0):
            return "Positive"
        else:
            return "Negative"
