class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        if nums[0] != 0:
            return 0
        left = 0 
        right = left +1
        while right < len(nums):
            if nums[left]+1 != nums[right]:
                return nums[left]+1
            left +=1 
            right = left+1
        return len(nums)
        
        