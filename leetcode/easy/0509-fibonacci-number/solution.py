class Solution(object):
    def function(self, num):
        if num == 0 or num == 1:
            return num
        return self.function(num - 1) + self.function(num - 2)
    def fib(self, n):
        answer = self.function(n)
        return answer