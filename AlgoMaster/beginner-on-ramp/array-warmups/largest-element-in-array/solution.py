class Solution:
    def largest_element(self, nums: List[int]) -> int:
        largest_num = nums[0]
        for i in nums:
            if i > largest_num:
                largest_num = i
        return largest_num
