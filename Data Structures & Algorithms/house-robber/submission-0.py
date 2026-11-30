class Solution:
    def rob(self, nums: List[int]) -> int:
        yes = 0
        no = 0
        for i in range(len(nums)):
            yes, no = no+nums[i], max(yes, no)
        return max(yes, no)