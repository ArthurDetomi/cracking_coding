class Solution:
    def check(self, nums: list[int]) -> bool:
        count = 0 

        N = len(nums)

        for i in range(N - 1):
            if nums[i] > nums[i + 1]:
                count += 1

        if count == 0:
            return True
        
        return count == 1 and nums[0] > nums[N - 1]