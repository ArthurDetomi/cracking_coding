class Solution(object):
    def count_around(self, l, c,grid, t_l, t_c):
      dr = [0, 0, 1, -1]
      dc = [1, -1, 0, 0]
      
      count = 0
      
      for i in range(4):
        line = l + dr[i]
        column = c + dc[i]
                
        if (line >= 0 and line < t_l) and (column >= 0 and column < t_c):
          value = grid[line][column]
          
          if value == 0:
            count += 1
        else:
          count += 1
      
      return count
        
    def islandPerimeter(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        TOTAL_LINES = len(grid)
        TOTAL_COLUMNS = len(grid[0])
        
        count = 0
        
        for i in range(TOTAL_LINES):
          for j in range(TOTAL_COLUMNS):
            if grid[i][j] == 1:
               count += self.count_around(i, j, grid, TOTAL_LINES, TOTAL_COLUMNS)
        
        return count
      
sol = Solution()

print(sol.islandPerimeter([[1, 0]]))
        
        