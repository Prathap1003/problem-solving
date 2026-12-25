class Solution:
    def flipLights(self, n: int, preses: int) -> int:
        if preses==0:
            return 1
        if n==1:
            return 2
        if n==2:
            if preses==1:
                return 3
            return 4
        if n>=3 and preses==1:
            return 4
        if preses==2:
            return 7
        return 8
        '''so answer must be in between 1 to 8 
        why we are getting 8 only and how we getting 8 only 
        '''
        count=0
        lst=[]

        
        