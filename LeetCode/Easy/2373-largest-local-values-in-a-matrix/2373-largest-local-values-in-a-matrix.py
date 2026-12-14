class Solution:
    def largestLocal(self, gird: list[list[int]]) -> list[list[int]]:
        matrix=[]
        for i in range(1,len(gird)-1):
            lst=[]
            for j in range(1,len(gird[0])-1):
                value=max(gird[i][j],gird[i][j-1],gird[i][j+1],gird[i-1][j-1],gird[i-1][j+1],gird[i-1][j],gird[i+1][j-1],gird[i+1][j+1],gird[i+1][j])
                lst.append(value)
            matrix.append(lst)
        return matrix

        