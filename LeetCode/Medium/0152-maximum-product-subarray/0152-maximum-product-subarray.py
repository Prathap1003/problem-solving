class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        front=1
        back=1
        answer=min(nums)
        j=len(nums)-1
        for i in range(len(nums)):
            front*=nums[i]
            back*=nums[j]
            answer=max(answer,front)
            answer=max(answer,back)
            if nums[i]==0:
                front=1
            if nums[j]==0:
                back=1
            j-=1
        return answer