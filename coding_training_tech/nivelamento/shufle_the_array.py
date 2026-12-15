class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
      answer = []
      x_i = 0
      y_i = n
      
      for _ in range(n):
        answer.append(nums[x_i])
        answer.append(nums[y_i])
        
        x_i += 1
        y_i += 1

      return answer
      
      
      
      
      