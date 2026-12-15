valor = input()

partes = valor.split(".")

parte_inteira = int(partes[0])

parte_frac = int(partes[1])

notas_disponiveis = [100, 50, 20, 10, 5, 2, 1]

moedas_disponiveis = [50, 25, 10, 5, 1]

notas_dic = {}

for nota in notas_disponiveis:
  if nota > parte_inteira:
    notas_dic[nota] = 0
    continue
  
  qtd = int(parte_inteira / nota)

  notas_dic[nota] = qtd
    
  parte_inteira -= (qtd * nota)
  

moedas_dic = {}

for moeda in moedas_disponiveis:
  if moeda > parte_frac:
    moedas_dic[moeda] = 0
    continue
  
  qtd = int(parte_frac / moeda)

  moedas_dic[moeda] = qtd
    
  parte_frac -= (qtd * moeda)
  

print("NOTAS:")
for i in range(len(notas_disponiveis) - 1):
  nota_atual = notas_disponiveis[i]
  
  print(f"{notas_dic[nota_atual]} nota(s) de R$ {nota_atual}.00")

print("MOEDAS:")
print(f"{notas_dic[notas_disponiveis[len(notas_disponiveis) - 1]]} moeda(s) de R$ 1.00")

for i in range(len(moedas_disponiveis)):
  moeda_atual = moedas_disponiveis[i]
  
  print(f"{moedas_dic[moeda_atual]} moeda(s) de R$ 0.{moeda_atual:02d}")