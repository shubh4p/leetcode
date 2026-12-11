class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        list1 = set(nums)
        
        if len(list1)!=len(nums):
            return True
        else :
            return False
        

        