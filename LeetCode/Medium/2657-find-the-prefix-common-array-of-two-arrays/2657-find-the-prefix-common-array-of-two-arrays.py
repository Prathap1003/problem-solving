class Solution:
    def findThePrefixCommonArray(self, A: List[int], B: List[int]) -> List[int]:
        answer=[]
        count=[0]*(max(A)+1)
        common=0
        for i in range(len(A)):
            count[A[i]]+=1
            if count[A[i]]==2:
                common+=1
            count[B[i]]+=1
            if count[B[i]]==2:
                common+=1
            answer.append(common)
        return answer
            
        