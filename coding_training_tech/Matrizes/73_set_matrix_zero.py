def print_matrix(matrix, n):
  for i in range(n):
    print(matrix[i])
    
class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        m = len(matrix[0])
        
        first_row_zero = any(matrix[0][j] == 0 for j in range(m))
        first_col_zero = any(matrix[i][0] == 0 for i in range(n))
        
        for i in range(1, n):
          for j in range(1, m):            
            if matrix[i][j]  == 0:
              matrix[i][0] = 0
              matrix[0][j] = 0
        
        for i in range(1, m):
          if matrix[0][i] == 0:
            for j in range(1, n):
              matrix[j][i] = 0
    
        for i in range(1, n):
          if matrix[i][0] == 0:
            for j in range(1, m):
              matrix[i][j] = 0
        
        if first_col_zero:
          for i in range(n):
            matrix[i][0] = 0
        
        if first_row_zero:
          for i in range(m):
            matrix[0][i] = 0
      
s = Solution()

print("first")
s.setZeroes(
    [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
)

print("second")  
s.setZeroes([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]])
print()