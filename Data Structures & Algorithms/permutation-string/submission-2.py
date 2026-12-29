class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d = {}
        s = set()
        l=0
        for elem in s1:
            d[elem] = d.get(elem,0) + 1
            s.add(elem)
            l+=1
        d2 = {}
        i = 0
        while i < len(s2):
            if i < l:
                if s2[i] in d: 
                    d[s2[i]]-=1
                    if d[s2[i]] == 0:
                        s.remove(s2[i])
            else:
                if not s:
                    return True
                
                if s2[i-l] in d:
                    d[s2[i-l]] = d.get(s2[i-l],0) +1
                    if d[s2[i-l]] > 0:
                        s.add(s2[i-l])
                
                if s2[i] in d: 
                    d[s2[i]]-=1
                    if d[s2[i]] == 0:
                        s.remove(s2[i])

            i+=1
        if not s:
            return True
        return False
        

        