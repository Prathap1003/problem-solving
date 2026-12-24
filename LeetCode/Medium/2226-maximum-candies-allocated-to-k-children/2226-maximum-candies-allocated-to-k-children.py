def safe(mid,candies,k):
    answer=0
    for i in candies:
        answer+=(i//mid)
    if answer>=k:
        return True
    return False
class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        l=1
        r=max(candies)
        ans=0
        while l<=r:
            mid=(l+r)//2
            if safe(mid,candies,k):
                l=mid+1
                ans=max(ans,mid)
            else:
                r=mid-1
        return ans

        