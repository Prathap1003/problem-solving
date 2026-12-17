def pridicate(mid,k,nums):
    count=1
    ans=0
    for i in nums:
        ans+=i
        if i>mid:
            return False
        if ans>mid:
            count+=1
            ans=i
    if count>k:
        return False
    return True
class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        l=0
        r=sum(nums)
        while l<=r:
            mid=(l+r)//2
            if pridicate(mid,k,nums):
                r=mid-1
            else:
                l=mid+1
        return l
        