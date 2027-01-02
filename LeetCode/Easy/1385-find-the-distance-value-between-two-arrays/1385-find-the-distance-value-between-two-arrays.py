class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr2.sort()
        count=0
        print(arr2)
        for value in arr1:
            l=0
            r=len(arr2)
            while l<r:
                mid=(l+r)//2
                if arr2[mid]>=value:
                    r=mid
                else:
                    l=mid+1
            left=abs(arr2[l-1]-value) if l>0 else float('inf')
            right=abs(arr2[l]-value) if l<len(arr2) else float('inf')
            if d<min(left,right):
                count+=1
        return count
        