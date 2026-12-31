class Solution:
    def reconstructQueue(self, people: list[list[int]]) -> list[list[int]]:
        lst=[[-1,-1]]*len(people)
        people.sort(key=lambda x:x[0])
        for i in range(len(people)):
            count=-1
            value=people[i][0]
            position=people[i][1]
            for j in range(len(people)):
                if lst[j][0]==-1 or lst[j][0]==value:
                    count+=1
                if count==position:
                    break
            lst[j]=people[i]
        return lst
