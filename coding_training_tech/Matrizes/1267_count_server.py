class Solution(object):
    def countServers(self, grid):
      """
      :type grid: List[List[int]]
      :rtype: int
      """
      
      # Ainda não é a solução ótima
      """
      Acho que a ótima seria contar a soma de linha
      e coluna e contar tbm a quantidade de servidores
      e inferir só com isso 
      """
      
      n = len(grid)
      m = len(grid[0])
      
      sum_lines = [0 for i in range(n)]
      sum_columns = [0 for i in range(m)]
      
      servers_pos = []
      
      for i in range(n):
        sum_l = 0
        for j in range(m):
          value = grid[i][j]
          
          if value == 1:
            sum_l += 1
            servers_pos.append((i, j))
          
          sum_columns[j] += value

        sum_lines[i] = sum_l
        
      qtd = len(servers_pos)
      
      answer = 0
      
      for i in range(qtd):
        server = servers_pos[i]
        
        l, c = server
        
        if sum_columns[c] > 1 or sum_lines[l] > 1:
          answer += 1
      
      return answer
          
      
          


sol = Solution()

print(
  sol.countServers(
    grid = [[1, 0], [0, 1]]
  )
)
print(
  sol.countServers(
    grid = [[1, 0], [1, 1]]
  )
)
print(
  sol.countServers(
    grid = [[1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
  )
)

print(
  sol.countServers(
    [[0,0,0,0],[1,1,1,1],[0,0,0,1],[0,0,1,1],[0,0,0,1]]
  )
)
            
print(
  sol.countServers(
    [[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,1,0],[0,0,1,0,0,0,0,0],[0,0,1,0,0,1,0,0]]
  )
)
           
            
            
        