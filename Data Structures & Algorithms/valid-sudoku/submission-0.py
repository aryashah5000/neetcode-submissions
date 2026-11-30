class Solution:
    def valid(self, elem: List[str]) -> bool:
        filElem = list(filter(lambda x : x != ".", elem))
        setElem = set(filElem)
        if len(filElem) != len(setElem):
            return False
        return True
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        sqr, col = {}, []
        for i in range(0, len(board)):
            oCol = []
            for j in range(0, len(board)):
                oCol.append(board[j][i])
            col.append(oCol)
        for i in range(0, len(board)):
            for j in range(0, len(board)):
                idx = int(int(i/3)*3+int(j/3))
                if idx not in sqr.keys():
                    sqr[idx] = []
                sqr[idx].append(board[i][j])
        for i in range(0, len(board)):
            if not self.valid(sqr[i]) or not self.valid(board[i]) or not self.valid(col[i]):
                return False
        return True