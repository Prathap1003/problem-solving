def valid(mid,target,nums):
    value=sum(nums[0:mid])
    if value>=target:
        return True
    for i in range(mid,len(nums)):
        value-=nums[i-mid]
        value+=nums[i]
        if value>=target:
            return True
    return False

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        value=1000000
        '''
        0 5 2 6 3 7
        '''
        l=1
        r=len(nums)
        while l<=r:
            mid=(l+r)//2
            if valid(mid,target,nums):
                value=min(value,mid)
                r=mid-1
            else:
                l=mid+1
        if value==1000000:
            return 0
        return value
        