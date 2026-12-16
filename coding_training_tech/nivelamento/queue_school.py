n, t = map(int, input().split())

queue = list(input())

for _ in range(t):
  queue_read_only = queue.copy()
      
  for i in range(n - 1):
    if queue_read_only[i] == "B" and queue_read_only[i + 1] == "G":
      temp = queue[i]
      
      queue[i] = queue[i + 1]   
      queue[i + 1] = temp

  
print("".join(queue))
    