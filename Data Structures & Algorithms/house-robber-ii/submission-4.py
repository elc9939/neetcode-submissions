class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 0: return 0
        if len(nums) <= 2: return max(nums)
        yesyes = 0
        noyes = nums[0]
        nono = 0
        yesno = nums[1]
        for i in range(len(nums)-2):
            yesyes, noyes = noyes+nums[i+2], max(yesyes, noyes)
            yesno, nono = nono+nums[i+2], max(yesno, nono)
        return max(yesno, noyes, nono)