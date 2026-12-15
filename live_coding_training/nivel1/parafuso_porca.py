def busca_binaria(array, num):
  inicio = 0
  
  SIZE = len(array)
  
  fim = len(array) - 1
  
  while inicio <= fim:
    indice_meio = int((inicio + fim) / 2)
    
    valor = array[indice_meio]
    
    if valor == num:
      pos_inicio = indice_meio
      pos_fim = indice_meio
      
      while pos_inicio > 0 and array[pos_inicio - 1] == valor:
        pos_inicio -= 1
      
      while pos_fim < SIZE - 1 and array[pos_fim + 1] == valor:
        pos_fim += 1
      
      return [pos_inicio, pos_fim]
    elif valor < num:
      inicio = indice_meio + 1
    else:
      fim = indice_meio - 1
  
  return [-1, -1]
    
  

while True:
  try:
    linha = input().strip()
    if not linha:
        continue
    N = int(linha)
    
    parafusos = []
    
    for _ in range(N):
      x, y = map(int, input().split())
      
      parafusos.extend([i for i in range(x, y + 1)])
    
    NUM = int(input())
    
    parafusos.sort()
    
    pos = busca_binaria(parafusos, NUM)
    
    if pos[0] >= 0:
      print(f"{NUM} found from {pos[0]} to {pos[1]}")
    else:
      print(f"{NUM} not found")
      
    
    
  except (EOFError, ValueError):

    break
