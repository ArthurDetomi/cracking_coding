N = int(input())

for _ in range(N):
  s = input()
  
  str = "".join(s.split())
  

  letter_freq = {}
  
  maior = 0
  
  for car in str:
    c = car.lower()
    
    if c not in letter_freq:
      letter_freq[c] = 1
    else:
      letter_freq[c] += 1
      
    if letter_freq[c] > maior:
      maior = letter_freq[c]
    
  for c in sorted(letter_freq.keys()):
    count = letter_freq[c]
    
    if count == maior:
      print(c, end="")
  
  print()
  