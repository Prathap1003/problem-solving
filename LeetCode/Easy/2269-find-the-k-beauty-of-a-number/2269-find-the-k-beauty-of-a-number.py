class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        string=str(num)
        count=0
        for i in range(len(string)-k+1):
            value=int(string[i:i+k])
            if value!=0 and num%value==0:
                count+=1
        return count