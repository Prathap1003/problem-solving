class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        nums.sort(reverse=True)
        print(nums)
        for i in range(len(nums)-1,-1,-1):  
            if k>0 and nums[i]<0:
                nums[i]=-nums[i]
                k-=1
            else:
                break
        value=min(nums)
        if value<0 and k%2==1:
            return sum(nums)+abs(2*value)
        elif k%2==1 and value>0:
            return sum(nums)-value-value
        else:
            return sum(nums)


        