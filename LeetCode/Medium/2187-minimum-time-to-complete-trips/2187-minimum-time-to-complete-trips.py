def valid(mid,time,total):
    answer=0
    for value in time:
        answer+=(mid//value)
    return answer<total

class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        l=1
        r=min(time)*totalTrips
        while l<=r:
            mid=(l+r)//2
            if valid(mid,time,totalTrips):
                l=mid+1
            else:
                r=mid-1
        return l

        