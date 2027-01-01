class Solution:
    def countDigits(self, n: int) -> int:
        count = 0
        for i in str(n):
            if i.isdigit():
                count += 1
        return count
