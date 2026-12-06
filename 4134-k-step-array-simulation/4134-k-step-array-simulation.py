class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        for _ in range(k):
            updated=nums.copy()
            n=len(nums)
            for i in range(n):
                if i>0 and nums[i]>nums[i-1]:
                    updated[i]+=1
                if i<n-1 and nums[i]<=nums[i+1]:
                    updated[i]-=1
            nums=updated
        return nums
        