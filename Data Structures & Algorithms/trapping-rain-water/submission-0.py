class Solution:
    def trap(self, height: List[int]) -> int:
        p1 = 0
        p2 = len(height) -1

        m1 = height[0]
        m2 = height[p2]

        t = 0

        while p1<p2:
            #pick lower height to slide, and then add height
            if m1<m2:
                p1+=1
                if height[p1] > m1:
                    m1 = height[p1]
                else:
                    t += m1 - height[p1]
            else:
                p2-=1
                if height[p2] > m2:
                    m2 = height[p2]
                else:
                    t += m2 - height[p2]
        return t