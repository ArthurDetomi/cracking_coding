class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        
        n = len(matrix)
        m = len(matrix[0])
        
        """
        Solução:
        
        Anda para o determinado lado até não conseguir mais
        Tem que marcar cada posição como visitado ao andar por cima
        [direita, baixo, esquerda,cima]  <- ->
        """
        
        response = []
        
        l, c = 0, 0        
        
        deve_continuar = True
        
        response.append(matrix[l][c])
        matrix[l][c] = "v"
        
        while deve_continuar:          
          deve_continuar = False
          
          # dir
          while self.isValid(l, c + 1, n, m) and matrix[l][c + 1] != "v":
            deve_continuar = True
            c += 1            
            response.append(matrix[l][c])
            matrix[l][c] = "v"
            
          # baixo
          while self.isValid(l + 1, c, n, m) and matrix[l + 1][c] != "v":
            deve_continuar = True
            l += 1            
            response.append(matrix[l][c])
            matrix[l][c] = "v"
          # esquerda
          while self.isValid(l, c - 1, n, m) and matrix[l][c - 1] != "v":
            deve_continuar = True
            c -= 1            
            response.append(matrix[l][c])
            matrix[l][c] = "v"
          # cima
          while self.isValid(l - 1, c, n, m) and matrix[l - 1][c] != "v":
            deve_continuar = True
            l -= 1            
            response.append(matrix[l][c])
            matrix[l][c] = "v"
          
        return response
      
    def isValid(self, l, c, n, m):
      return l >= 0 and l < n and c >=0 and c < m
          
          
          
sol = Solution()

print(
  sol.spiralOrder([[1,2,3],[4,5,6],[7,8,9]])
)      
          
print(
  sol.spiralOrder(
    matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
  )
)       
            
            