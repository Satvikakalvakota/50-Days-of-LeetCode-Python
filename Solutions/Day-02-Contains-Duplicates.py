class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        print(len(nums))
        s1=set(nums)
        print(len(s1))
        if len(nums)>len(s1):
            return True
        elif len(nums)==len(s1):
            return False 
        else: 
            return False  

        
