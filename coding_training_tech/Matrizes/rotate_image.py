def print_matrix(matrix, lines):
  for i in range(lines):
    print(matrix[i])

class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        N = len(matrix)
        
        for i in range((N + 1)//2):
          for j in range(N//2):
            cur_i, cur_j = i, j
            
            current_value = matrix[cur_i][cur_j]
            
            for _ in range(4):
              cur_i, cur_j = cur_j, N - 1 - cur_i
              
              prev_value = current_value
              
              current_value = matrix[cur_i][cur_j]
              
              matrix[cur_i][cur_j] = prev_value
              
              
            
           
        
s = Solution()

  
L = 3
matrix = [
  [1,2,3],
  [4,5,6],
  [7,8,9]
]

s.rotate(matrix)

print_matrix(matrix, L)
        
        