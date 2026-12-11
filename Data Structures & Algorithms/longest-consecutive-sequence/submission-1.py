class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0: return 0
        d = {}
        # number : low, high, max
        for elem in nums:
            if elem not in d:
                lo = d[elem-1][0] if elem-1 in d else elem
                hi = d[elem+1][1] if elem+1 in d else elem
                d[elem] = [elem, elem, 0]
                m = d[lo][2] + d[hi][2] + 1
                d[lo] = [lo, hi, m] 
                d[hi] = [lo, hi, m] 
        return max([elem[2] for elem in d.values()])
