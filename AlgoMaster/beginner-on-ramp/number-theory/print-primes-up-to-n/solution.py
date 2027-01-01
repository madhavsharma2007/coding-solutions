class Solution:
    def isPrime(self, num: int) -> bool:
        if num <= 1:
            return False
        for i in range(2, int((num ** 0.5) + 1)):
            if num % i == 0:
                return False
        return True

    def primesUpTo(self, n: int) -> list[int]:
        result = []
        for num in range(2, n + 1):
            if self.isPrime(num):
                result.append(num)
        return result
