def valid(mid,time,total):
    answer=0
    for value in time:
        answer+=(mid//value)
    return answer<total

class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        l=1
        r=1000000000000000
        ans=0
        while l<=r:
            mid=(l+r)//2
            if valid(mid,time,totalTrips):
                l=mid+1
                ans=max(ans,mid)
            else:
                r=mid-1
        return ans+1

        