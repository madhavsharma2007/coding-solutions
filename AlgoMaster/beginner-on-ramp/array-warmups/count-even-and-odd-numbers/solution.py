class Solution:
    def count_even_odd(self, nums: List[int]) -> List[int]:
        even_count = 0
        odd_count = 0
        for i in nums:
            if i % 2 == 0:
                even_count += 1
            elif i % 2 != 0:
                odd_count += 1
        return [even_count, odd_count]
