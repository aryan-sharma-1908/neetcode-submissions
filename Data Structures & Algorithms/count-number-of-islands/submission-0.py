class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    self.visitIsland(grid,i,j)
                    count += 1

        return count

        
    def visitIsland(self,grid,i,j):
        directions = [(-1,0),(0,-1),(1,0),(0,1)]
        grid[i][j] = 'x'
        for dx,dy in directions:
            nx = dx + i
            ny = dy + j
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == '1':
                self.visitIsland(grid,nx,ny)