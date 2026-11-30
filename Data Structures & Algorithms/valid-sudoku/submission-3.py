class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen1 = set()
        seen2 = set()
        for i in range(0, 3):
            for j in range(0, 3):
                seen1.clear()
                for k in range(3*i, 3*i+3):
                    for l in range (3*j, 3*j+3):
                        if board[k][l].isnumeric():
                            if board[k][l] in seen1:
                                return False
                            else:
                                seen1.add(board[k][l])
        for i in range(9):
            seen1.clear()
            seen2.clear()
            for j in range(9):
                if board[i][j].isnumeric():
                    if board[i][j] in seen1:
                        return False
                    else:
                        seen1.add(board[i][j])
                if board[j][i].isnumeric():
                    if board[j][i] in seen2:
                        return False
                    else:
                        seen2.add(board[j][i])
        return True