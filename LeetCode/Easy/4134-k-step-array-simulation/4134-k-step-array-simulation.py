class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        for j in range(k):
            lst=nums.copy()
            for i in range(len(nums)):
                if i>0 and nums[i]>nums[i-1]:
                    lst[i]+=1
                if i<len(nums)-1 and nums[i]<=nums[i+1]:
                    lst[i]-=1
            nums=lst.copy()
        return nums

        