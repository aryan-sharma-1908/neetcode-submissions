class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m,n = len(board),len(board[0])
        directions = [(-1,0),(0,-1),(1,0),(0,1)]
        picked = [[False for _ in range(n)] for _ in range(m)]
        def dfs(row,col,i):
            if board[row][col] !=  word[i]:
                return False
            if i == len(word) - 1:
                return True

            picked[row][col] = True

            for dx,dy in directions:
                nrow = dx + row
                ncol = dy + col

                if 0 <= nrow < m and 0 <= ncol < n and not picked[nrow][ncol]:
                    if dfs(nrow,ncol,i+1):
                        picked[row][col] = False
                        return True

            picked[row][col] = False
            return False
                    
                        
        for row in range(m):
            for col in range(n):
                if board[row][col] == word[0]:
                    if dfs(row,col,0):
                        return True
        return False


            

            