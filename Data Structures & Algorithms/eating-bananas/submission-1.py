class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        bot, top = 1, max(piles)
        m = top
        while bot < top:
            mid = (bot+top) // 2
            val = sum(-(-p//mid) for p in piles)
            if val <= h:
                top = mid
            else:
                bot = mid + 1
        return bot