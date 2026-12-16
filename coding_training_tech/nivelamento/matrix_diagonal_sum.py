class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
      sum_diagonal = 0
      
      N = len(mat[0])
      
      idx = 0
      idx2 = N - 1
    
      for _ in range(N):
        sum_diagonal += mat[idx][idx]
        
        if idx != idx2:
          sum_diagonal += mat[idx][idx2]
        
        idx += 1
        idx2 -= 1
  
      return sum_diagonal
        
sol = Solution()


print(sol.diagonalSum())      
       
      
