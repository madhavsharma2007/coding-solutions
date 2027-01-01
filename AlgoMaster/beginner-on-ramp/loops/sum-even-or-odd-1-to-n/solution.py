class Solution:
    def sum_by_parity(self, n: int, parity: str) -> int:
        sum = 0
        if (parity == "even"):
            for i in range(1,n+1):
                if i % 2 == 0:
                    sum += i
            return sum
        elif(parity == "odd"):
            for i in range(1,n+1):
                if i % 2 != 0:
                    sum += i
            return sum
