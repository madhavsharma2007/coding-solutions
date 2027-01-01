from typing import List


class Solution:

    def second_largest(self, nums: List[int]) -> int:
        unique_nums = sorted(set(nums))
        return unique_nums[-2] if len(unique_nums) >= 2 else -1
