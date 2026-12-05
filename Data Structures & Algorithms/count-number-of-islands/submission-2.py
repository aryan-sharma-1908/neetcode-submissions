class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        q = deque()
        directions = [(-1,0),(0,-1),(1,0),(0,1)]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    count += 1
                    q.append((i,j))
                    grid[i][j] = 'x'
                while q:   
                    row,col = q.popleft()
                    for dx,dy in directions:
                        nx = dx + row
                        ny = dy + col
                        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == '1':    
                            grid[nx][ny] = 'x'
                            q.append((nx,ny))

        return count