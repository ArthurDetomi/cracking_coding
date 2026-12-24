class Solution(object):
    
    def countBattleships(self, board):
        """
        :type board: List[List[str]]
        :rtype: int
        """
        
        N = len(board)
        M = len(board[0])
        
        count = 0
        
        for i in range(N):
          for j in range(M):
            value = board[i][j]
            
            if value == ".":
              continue
            
            l_aux = i - 1
            c_aux = j - 1
            
            if c_aux < 0 or board[i][c_aux] == ".":
              if l_aux < 0 or board[l_aux][j] == ".":
                count += 1
                
        return count


def print_matrix(matrix, n):
  for i in range(n):
    print(matrix[i])
    

case_1 = [["X",".",".","X"],[".",".",".","X"],[".",".",".","X"]]

case_2 = [["."]]

print_matrix(
  case_1, len(case_1)
)

sol = Solution()

print(
  sol.countBattleships(
    case_1
  )
)

print(
  sol.countBattleships(
    case_2
  )
)

n = 6

case_3 = [["." for _ in range(n)] for _ in range(n)]

print_matrix(case_3, n)