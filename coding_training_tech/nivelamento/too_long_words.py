def make_abbreviation(string: str) -> str:
  answer = [string[0]]

  size = len(string)
  
  number_between = size - 2
  
  answer.append(str(number_between))
  
  answer.append(string[size - 1])
  
  return "".join(answer)
  
N = int(input())

for _ in range(N):
  word = input()
  
  if len(word) > 10:
    print(make_abbreviation(word))
  else:
    print(word)
  