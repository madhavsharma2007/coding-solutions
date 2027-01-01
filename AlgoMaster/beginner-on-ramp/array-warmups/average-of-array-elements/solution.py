class Solution:
    def array_average(self, nums: List[int]) -> float:
        sum = 0
        count = 0
        for i in nums:
            sum += i
            count += 1
        ave = sum / count
        return ave
