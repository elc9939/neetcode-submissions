class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(9):
            s1 = set()
            s2 = set()
            s3 = set()
            for j in range(9):
                a, b, c = board[i][j], board[j][i], board[(i//3)*3+j//3][(i%3)*3+j%3]
                if a != '.' and a in s1: return False
                if b != '.' and b in s2: return False
                if c != '.' and c in s3: return False
                s1.add(a)
                s2.add(b)
                s3.add(c)
        return True