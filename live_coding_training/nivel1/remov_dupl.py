# print(ord('A'))  # Saída: 65
# print(chr(65))   # Saída: 'A'
def first(string: str):
  result = []
  
  for c in string:
    if c.isalpha():
      result.append(chr(ord(c) + 3))
    else:
      result.append(c)
      
  return "".join(result)

def second(string: str):
  result = []
  
  for i in range(len(string) - 1, -1, -1):
    result.append(string[i])
  
  return "".join(result)
  

def third(string: str):
  full_size = len(string)
  
  half_size = int(full_size / 2)

  result = []  
    
  for i in range(full_size):
    c = string[i]
    
    if i >= half_size:
      result.append(chr(ord(c) - 1))
    else:
      result.append(c)
  
  return "".join(result)
  

def criptografar(string: str):
  res = first(string)

  res = second(res)
    
  res = third(res)
  
  return res

N = int(input())

for _ in range(N):
  str = input()

  print(criptografar(str))


