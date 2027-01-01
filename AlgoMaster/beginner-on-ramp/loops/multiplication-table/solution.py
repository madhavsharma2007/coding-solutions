class Solution:
    def multiplicationTable(self, n: int) -> list[int]:
        result = []
        for i in range(1,11):
            result.append(i*n)
        return result
