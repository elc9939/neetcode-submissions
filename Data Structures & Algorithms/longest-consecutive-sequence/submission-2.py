class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()
        m = 0
        for elem in nums:
            s.add(elem)
        for elem in s:
            if elem-1 not in s:
                c = 0
                while elem in s:
                    elem +=1
                    c +=1
                    if c>m: m=c
        return m
            
