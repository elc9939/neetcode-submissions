class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        lst = set()
        if n==0:
            return [""]
        
        for i in range(n-1):
            a=self.generateParenthesis(n-i-1)
            b=self.generateParenthesis(i+1)
            for elem in a:
                for elemy in b:
                    lst.add(elem+elemy)
        for elem in self.generateParenthesis(n-1):
            lst.add("(" + elem + ")")
        return list(lst)
