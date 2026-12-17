class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            seen = set()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    print("trigger",board[i][j])
                    return False
                else:
                    seen.add(board[i][j])
        
        for i in range(9):
            seen = set()
            for j in range(9):
                if board[j][i] == ".":
                    continue
                if board[j][i] in seen:
                    #print("trigger",board[i][j],i,j)
                    return False
                else:
                    seen.add(board[j][i])
        
        corners = {(0,0),(0,3),(0,6),(3,0),(3,3),(3,6),(6,0),(6,3),(6,6)}

        for r,c in corners:
            seen = set()

            for i in range(r,r+3):
                for j in range(c,c+3):
                    if board[i][j] == ".":
                        continue
                    if board[i][j] in seen:
                        return False
                    else:
                        seen.add(board[i][j])
        return True
            
                     