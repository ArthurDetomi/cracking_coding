N = int(input())

count = 0

for _ in range(N):
  sum = 0
  
  numbers = list(map(int, input().split()))
  
  for i in range(3):
    sum += numbers[i]
  
  if sum >= 2:
    count += 1

print(count)