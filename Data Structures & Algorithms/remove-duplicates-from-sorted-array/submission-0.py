class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
       k=0
       m=1

       while m < len(nums):

        if nums[k] != nums[m]:
                k+=1
                nums[k] = nums[m]

        m+=1

       return k+1
        
