class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if not nums: return False
        i = 0 
        j = nums[0]
        while i<len(nums)-1 and j>0:
            i+=1
            j-=1
            j=max(nums[i], j)
        return i==len(nums)-1