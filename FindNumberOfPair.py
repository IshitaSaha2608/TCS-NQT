# Given an array of integers and a target sum, find the number of pairs in the array that add up to the target sum.
def FindPair(ls, target):
    countPair=0
    for i in range(0,len(ls)-1,+1) :
        for j in range(i+1,len(ls),+1):
            if ls[i]+ls[j] == target:
                countPair+=1
    return countPair
print(FindPair([2,4,6,3,5,1],7))