class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        first_one=ord(coordinate1[0])-ord('a')+int(coordinate1[1])+1
        second_one=ord(coordinate2[0])-ord('a')+int(coordinate2[1])+1
        if first_one%2==second_one%2:
            return True
        else:
            return False
        