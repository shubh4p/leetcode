class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0
        max_gap = 0
        nums.sort() 
        for i in range (1,len(nums)):
            gap = nums[i] - nums[i-1]
            if max_gap < gap:
                max_gap = gap
        return max_gap


        