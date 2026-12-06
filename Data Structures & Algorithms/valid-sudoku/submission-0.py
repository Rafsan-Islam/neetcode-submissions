class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        '''
        so just like with contains duplicate, for this valid sudoku we go through the 3 x 3
        sub boxes must not contain a duplice. so basically we are looping thorugh the 3x3 to check if there are any dupkicates if theree are we return false, if there arent then we return true
        '''

        rows = {}
        col = {}
        box = {}
        for i in range(len(board)):
            for j in range(len(board)):
                val = board[i][j]
                if val == ".":
                    continue
                if i not in rows:
                    rows[i] = set()
                if val in rows[i]:
                    return False
                rows[i].add(val)
                if j not in col:
                    col[j] = set()
                if val in col[j]:
                    return False
                else:
                    col[j].add(val)
                key = (i // 3, j //3)

                if key not in box:
                    box[key] = set()
                if val in box[key]:
                    return False
                else:
                    box[key].add(val)
                    
        return True
                    
