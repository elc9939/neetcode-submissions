class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_freq = 0
        left = 0
        right = -1
        d = {}
        max_window =0
        for i in range(len(s)):
            right += 1
            d[s[right]] = d.get(s[right], 0) + 1
            max_freq = max(d[s[right]], max_freq)
            while right-left+1 > k + max_freq:
                d[s[left]]-=1
                left += 1
            max_window = max(max_window, right-left+1)
        return max_window