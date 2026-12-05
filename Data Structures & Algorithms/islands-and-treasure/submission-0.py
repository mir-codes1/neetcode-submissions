class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2**31 - 1

        # run bfs from every chest

        # first find where each chest is
        chests = set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    chests.add((i, j))
        
        # run bfs from every chest at once
        
        q = collections.deque()
        for i, j in chests:
            q.append((i, j, 1))
        
        while q:
            row, col, dist = q.popleft()
            
            directions = [[0, 1], [1, 0], [-1, 0], [0, -1]]
            for dr, dc in directions:
                r = row + dr
                c = col + dc

                if r in range(len(grid)) and c in range(len(grid[0])) and grid[r][c] > dist and grid[r][c] != -1:
                    # cell is in bounds and good to replace
                    # test curr_val >= dist if fail
                    
                    grid[r][c] = dist
                    q.append((r, c, dist+1))
