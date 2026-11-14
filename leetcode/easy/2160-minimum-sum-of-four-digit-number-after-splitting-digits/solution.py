class Solution(object):
    def minimumSum(self, num):
        arr = []
        while num > 0:
            arr.append(num % 10)
            num //= 10
        arr.sort()
        new1 = arr[0] * 10 + arr[3]
        new2 = arr[1] * 10 + arr[2]
        return(new1 + new2)        