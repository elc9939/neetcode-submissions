class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = []
        result = []
        c = [0,0]
        for i in range(len(temperatures)-1, -1, -1):
            
            while s and temperatures[i] >= s[len(s)-1][0]:
                c = s.pop()
            result.append(s[-1][1] - i if s else 0)
            s.append([temperatures[i], i])

        result.reverse()
        return result