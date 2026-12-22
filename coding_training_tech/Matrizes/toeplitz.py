class Solution(object):
    def isToeplitzMatrix(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: bool
        """
        TOTAL_LINES = len(matrix)
        TOTAL_COLUMNS = len(matrix[0])
        
        table = {}
        
        for i in range(TOTAL_LINES):
          for j in range(TOTAL_COLUMNS):
            key = i - j
            
            if key not in table:
              table[key] = matrix[i][j]
            else:
              if table[key] != matrix[i][j]:
                return False

        return True    

sol = Solution()


print(sol.isToeplitzMatrix([[1,2],[2,2]]))

print(sol.isToeplitzMatrix([[1,2,3,4],[5,1,2,3],[9,5,1,2]]))
            
            
        
        
        
        
        