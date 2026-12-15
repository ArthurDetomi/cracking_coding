risada = input()

str1 = []

vogais = {"a", "e", "i", "o", "u"}

for c in risada:
  if c in vogais:
    str1.append(c)
  

str2 = list(reversed(str1))

count = 0
  
size = len(str1) 
  
for i in range(size):
  if str1[i] == str2[i]:
    count += 1

print("S" if count == size else "N")