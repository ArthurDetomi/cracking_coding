def print_matrix(matrix):
  for i in range(9):
    print(matrix[i])

class Solution(object):
    def _isValidNumber(self, n):
      n = int(n)
      return n >= 1 and n <= 9
  
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        N = 9
        
        for i in range(N):
          columns = set()
          lines = set()
          
          for j in range(N):
            # Verify lines
            if board[i][j] != "." and self._isValidNumber(board[i][j]): 
              if board[i][j] in lines:
                return False
              else:
                lines.add(board[i][j])
            #Verify columns
            if board[j][i] != "." and self._isValidNumber(board[j][i]):
              if board[j][i] in columns:
                return False
              else:
                columns.add(board[j][i])
          # Verify 3 grids
          if i % 3 == 0:
            aux_l = i
            aux_c = 0
            for j in range(3):
              grid = set()
            
              for k in range(aux_l, aux_l + 3):
                for u in range(aux_c, aux_c + 3): 
                  if board[k][u] != "." and self._isValidNumber(board[k][u]):
                    if board[k][u] in grid:
                      return False
                    else:
                      grid.add(board[k][u])
             
              aux_c += 3
        
        return True     
              
        
            
sol = Solution()

print(
  sol.isValidSudoku(
    board = [["5", "3", ".", ".", "7", ".", ".", ".", "."], ["6", ".", ".", "1", "9", "5", ".", ".", "."], [".", "9", "8", ".", ".", ".", ".", "6", "."], ["8", ".", ".", ".", "6", ".", ".", ".", "3"], ["4", ".", ".", "8", ".", "3", ".", ".", "1"], ["7", ".", ".", ".", "2", ".", ".", ".", "6"], [".", "6", ".", ".", ".", ".", "2", "8", "."], [".", ".", ".", "4", "1", "9", ".", ".", "5"], [".", ".", ".", ".", "8", ".", ".", "7", "9"]]
  )
)

print(
  sol.isValidSudoku(
    board = [["8", "3", ".", ".", "7", ".", ".", ".", "."], ["6", ".", ".", "1", "9", "5", ".", ".", "."], [".", "9", "8", ".", ".", ".", ".", "6", "."], ["8", ".", ".", ".", "6", ".", ".", ".", "3"], ["4", ".", ".", "8", ".", "3", ".", ".", "1"], ["7", ".", ".", ".", "2", ".", ".", ".", "6"], [".", "6", ".", ".", ".", ".", "2", "8", "."], [".", ".", ".", "4", "1", "9", ".", ".", "5"], [".", ".", ".", ".", "8", ".", ".", "7", "9"]]
  )
)


print(
  sol.isValidSudoku(
  [[".",".",".",".","5",".",".","1","."],[".","4",".","3",".",".",".",".","."],[".",".",".",".",".","3",".",".","1"],["8",".",".",".",".",".",".","2","."],[".",".","2",".","7",".",".",".","."],[".","1","5",".",".",".",".",".","."],[".",".",".",".",".","2",".",".","."],[".","2",".","9",".",".",".",".","."],[".",".","4",".",".",".",".",".","."]]
  )
)