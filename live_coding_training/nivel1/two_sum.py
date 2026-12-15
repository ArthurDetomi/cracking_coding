N = int(input())

for _ in range(N):
  ent = input().split()
  
  valor1, valor2 = map(int, ent)
  
  maior_valor = max(valor1, valor2)
  
  menor_valor = min(valor1, valor2)
  
  soma = 0  
  for i in range(menor_valor + 1, maior_valor):
    if i % 2 != 0:
      soma += i
  
  print(soma) 
    