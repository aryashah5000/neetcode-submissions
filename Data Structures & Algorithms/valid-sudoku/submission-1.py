class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        sqr = {}
        for i in range(len(board)):
            sqr[i] = []

            seen = set()
            for j in range(len(board[0])):
                if board[i][j] != ".":
                    if board[i][j] in seen:
                        return False
                    else:
                        seen.add(board[i][j])

        for i in range(len(board[0])):
            seen = set()
            for j in range(len(board)):
                if board[j][i] != ".":
                    if board[j][i] in seen:
                        return False
                    else:
                        seen.add(board[j][i])
        
        for square in sqr.keys():
            seen = set()
            for i in range(0, 3):
                for j in range(0, 3):
                    row = (square // 3) * 3 + i
                    col = (square % 3) * 3 + j
                    if board[row][col] != ".":
                        if board[row][col] in seen:
                            return False
                        else:
                            seen.add(board[row][col])
        return True
        