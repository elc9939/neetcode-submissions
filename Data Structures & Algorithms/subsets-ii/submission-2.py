class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        d = {}

        for elem in nums:
            d[elem] = d.get(elem,0) + 1

        s = 1
        lst = [[key,value] for key,value in d.items()]
        lst.sort(key=lambda x:x[0])
        for elem in d:
            s*=d[elem]+1

        fin = []
        for n in range(s):
            q=n
            temp = []
            for i in range(len(lst)):
                for j in range(q%(lst[i][1]+1)):
                    temp.append(lst[i][0])
                q//=(lst[i][1]+1)
            fin.append(temp)
        return fin

